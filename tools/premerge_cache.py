#!/usr/bin/env python3
"""premerge_cache.py: reuse a premerge job's PASS only when every traced input of the job is unchanged.

tools/premerge.sh runs each job under `strace -ff` and, when the job passes, this script stores one entry:
the job's command and environment (the key) and the state of every path any process of the job opened,
stat-ed, listed, executed, or probed and found absent (the inputs). A later premerge reuses that PASS only if
its own command and environment give the same key and every input is in the same state now:
  absent stays absent; a regular file has the same bytes (sha256) and permission bits; a directory listed by
  the job has the same entries, each with the same type; a symlink read as a link has the same target; any other
  path has the same type. Two inputs the kernel uses without a traced call are added: each folder a ".." in a
  checkout path steps out of (it must still be a folder, not a link), and each #! interpreter (recursively) and
  ELF loader (PT_INTERP) of every file the job ran. The CPU's model and feature flags are part of the key. Not inputs: the clock, randomness and the CPU count, so a job
  whose result depends on them could reuse a stale PASS (no job of the gate does today).
Each job runs in its own checkout of the commit; paths inside it are stored relative to it, with their
state in the run's untouched reference checkout, so a PASS on one commit is reused on another commit only
where the job could not see the difference. A job that uses git metadata (history) always runs. Anything the tracer cannot account for makes the job
uncacheable (it simply reruns next time): a write outside the job's own folder (its tree and scratch), a network or
socket connection, io_uring, an unknown file syscall, openat2 with RESOLVE_ flags, execveat, running a file it wrote, a
#! line the kernel would cut or a file that is neither #! nor ELF, a path it cannot resolve, an input that changed while the job
ran (ctime at or after the job's start), or a state that disagrees with what strace observed.
A damaged entry (bad JSON, wrong checksum, wrong key) is ignored and removed; the job reruns.

  premerge_cache.py lookup <cache> <jobs.jsonl>     writes <out>.hit for each job that can reuse a PASS
  premerge_cache.py record <cache> <jobs.jsonl>     stores an entry for each traced job that passed

jobs.jsonl: one JSON object per job: i, name, cmd, env (dict), repo (reference checkout), tree (the job's own
checkout), work, job (the job's folder: tree, scratch, pytest basetemp), out, trace (prefix or null), and after
the run start_ns, rc, partial, seconds.
"""
import errno
import hashlib
import json
import os
import re
import stat
import struct
import subprocess
import sys
import time

VERSION = 2
KEEP_PER_KEY = 8
MAX_AGE_S = 14 * 86400
MARGIN_NS = 1_000_000_000        # an input whose ctime is within 1 s of the job's start counts as changed

HEX = r'"((?:\\x[0-9a-f]{2})*)"'
ANN = r'<((?:\\x[0-9a-f]{2})*)>'


def unhex(s):
    return os.fsdecode(bytes.fromhex(s.replace("\\x", "")))


# ---------------------------------------------------------------- strace parsing

def split_args(s):
    """Split a syscall argument string at top-level commas. With -xx every string and every -y fd
    annotation is \\xNN, so no quote, comma or bracket hides inside one."""
    out, depth, cur, i = [], 0, [], 0
    while i < len(s):
        c = s[i]
        if c in '"<':
            j = s.find('"' if c == '"' else ">", i + 1)
            if j < 0:
                j = len(s) - 1
            cur.append(s[i:j + 1]); i = j + 1; continue
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        if c == "," and depth == 0:
            out.append("".join(cur).strip()); cur = []
        else:
            cur.append(c)
        i += 1
    if cur or out:
        out.append("".join(cur).strip())
    return out


LINE = re.compile(r"^([a-z_0-9]+)\((.*)\)\s+= (.*)$")
FD_TOKEN = re.compile(r"^(AT_FDCWD|-?\d+)(?:" + ANN + r")?$")

READ_PATH0 = {"stat": True, "lstat": False, "access": True, "readlink": False, "execve": True,
              "statfs": True, "chdir": True, "open": None, "truncate": "w", "chmod": "w", "chown": "w",
              "lchown": "w", "utime": "w", "utimes": "w", "creat": "w", "mkdir": "w", "rmdir": "w",
              "unlink": "w", "mknod": "w", "setxattr": "w", "lsetxattr": "w", "removexattr": "w",
              "lremovexattr": "w"}
AT_CALLS = {"openat", "openat2", "newfstatat", "fstatat64", "statx", "faccessat", "faccessat2",
            "readlinkat", "execveat", "mkdirat", "unlinkat", "fchmodat", "fchmodat2", "fchownat",
            "utimensat", "futimesat", "mknodat", "name_to_handle_at"}
# Calls that name no path, or whose path effect is handled above (fd-based copies act on fds whose open was
# recorded). Every other traced call, including xattr reads, inotify and mounts, makes the job uncacheable.
IGNORED = {"getcwd", "exit", "exit_group", "wait4", "waitid", "kill", "tkill", "tgkill", "socket",
           "socketpair", "getpeername", "getsockname", "getsockopt", "setsockopt", "recvfrom", "recvmsg",
           "recvmmsg", "shutdown", "listen", "accept", "accept4", "rt_sigqueueinfo", "rt_tgsigqueueinfo",
           "pidfd_open", "pidfd_send_signal", "pidfd_getfd", "unshare", "setns", "fork", "vfork", "clone",
           "clone3", "memfd_create", "arch_prctl", "set_tid_address", "sendfile", "sendfile64",
           "copy_file_range", "splice", "tee"}


class Trace:
    """What one job's process tree touched: inputs (path, follow) -> {"list": bool, "obs": set}, writes, problems."""

    def __init__(self):
        self.inputs = {}
        self.writes = set()
        self.symlinks = []
        self.problems = []
        self.execs = []         # (path, cwd, succeeded) of every execve: the kernel loads the #! or ELF interpreter untraced

    def touch(self, path, follow, obs=None, listed=False):
        e = self.inputs.setdefault((path, follow), {"list": False, "obs": set()})
        e["list"] |= listed
        if obs:
            e["obs"].add(obs)


def observe(res, call, args):
    """What strace saw: 'absent', 'present', 'D'/'F'/'L'/'C' (type), or None (another error)."""
    if res.startswith("-1 "):
        code = res.split()[1]
        return "absent" if code in ("ENOENT", "ENOTDIR") else None
    m = re.search(r"st(?:x)?_mode=S_IF([A-Z]+)", ",".join(args))
    if m:
        return {"DIR": "D", "REG": "F", "LNK": "L", "CHR": "C", "BLK": "C"}.get(m.group(1), "present")
    return "present"


def parse(prefix, root_cwd):
    """Parse the files <prefix>.<pid> written by strace -ff -xx -y."""
    t = Trace()
    d, base = os.path.split(prefix)
    files = {}
    for f in os.listdir(d):
        if f.startswith(base + ".") and f[len(base) + 1:].isdigit():
            files[int(f[len(base) + 1:])] = os.path.join(d, f)
    if not files:
        t.problems.append("no trace"); return t
    lines = {p: open(fp, encoding="ascii", errors="replace").read().splitlines() for p, fp in files.items()}
    children, shared_fs = {}, set()
    for p, ls in lines.items():
        for ln in ls:
            m = LINE.match(ln)
            if m and m.group(1) in ("clone", "clone3", "fork", "vfork") and re.match(r"^\d+", m.group(3)):
                c = int(re.match(r"^\d+", m.group(3)).group(0))
                children.setdefault(p, []).append(c)
                if "CLONE_FS" in m.group(2):
                    shared_fs.add(c)
    kids = {c for cs in children.values() for c in cs}
    roots = [p for p in lines if p not in kids]
    if len(roots) != 1:
        t.problems.append("process tree has %d roots" % len(roots)); return t
    cwd = {roots[0]: root_cwd}
    order, seen = [roots[0]], set()
    while order:
        p = order.pop(0)
        if p in seen:
            continue
        seen.add(p)
        _parse_pid(t, p, lines.get(p, []), cwd, children, shared_fs)
        order.extend(children.get(p, []))
    if set(lines) - seen:
        t.problems.append("unreached processes")
    return t


def _resolve(t, fdtok, path, cwd_now):
    if path.startswith("/"):
        return path
    base = None
    if fdtok is None:
        base = cwd_now
    else:
        m = FD_TOKEN.match(fdtok)
        if m and m.group(2) is not None:
            base = unhex(m.group(2))
        elif m and m.group(1) == "AT_FDCWD":
            base = cwd_now
    if base is None:
        t.problems.append("cannot resolve relative path %r" % path); return None
    return base if path == "" else base.rstrip("/") + "/" + path


def _str(t, a):
    m = re.match("^" + HEX + "$", a)
    if not m:
        if a == "NULL":
            return None
        t.problems.append("unparsed string argument %r" % a[:80]); return None
    return unhex(m.group(1))


def _parse_pid(t, pid, ls, cwd, children, shared_fs):
    cur = cwd.get(pid)
    made_fs_child = False
    kid_iter = iter(children.get(pid, []))
    for ln in ls:
        if ln.startswith("---") or ln.startswith("+++"):
            continue
        if "resumed>" in ln or "<unfinished" in ln or '"...' in ln or "\"..." in ln:
            t.problems.append("split or cut trace line"); continue
        m = LINE.match(ln)
        if not m:
            t.problems.append("unparsed trace line %r" % ln[:80]); continue
        call, args, res = m.group(1), split_args(m.group(2)), m.group(3)
        if args and args[0].startswith("AT_FDCWD<"):
            cur = unhex(FD_TOKEN.match(args[0]).group(2))       # the kernel's own cwd, shown by -y
        if call in ("clone", "clone3", "fork", "vfork"):
            if re.match(r"^\d+", res):
                c = next(kid_iter, None)
                if c is not None:
                    cwd[c] = cur
                    made_fs_child |= c in shared_fs
            continue
        if call in ("chdir", "fchdir"):
            if pid in shared_fs or made_fs_child:
                t.problems.append("chdir in a process that shares its cwd"); continue
            if call == "chdir":
                p = _str(t, args[0])
                p = _resolve(t, None, p, cur) if p is not None else None
                if p is None:
                    cur = None; continue
                t.touch(p, True, observe(res, call, args))
                if res.startswith("0"):
                    cur = p
            elif res.startswith("0"):
                mm = FD_TOKEN.match(args[0])
                cur = unhex(mm.group(2)) if mm and mm.group(2) is not None else None
            continue
        if call in ("listxattr", "llistxattr", "getxattr", "lgetxattr", "flistxattr", "fgetxattr"):
            if call.startswith("f"):
                mm = FD_TOKEN.match(args[0])
                p = unhex(mm.group(2)) if mm and mm.group(2) is not None else None
                if p is None:
                    t.problems.append("xattr read on an unnamed fd"); continue
                follow = True
            else:
                p = _str(t, args[0]); p = _resolve(t, None, p, cur) if p is not None else None
                if p is None:
                    continue
                follow = not call.startswith("l")
            t.touch(p, "xattr" if follow else "lxattr")
            continue
        if call in ("getdents", "getdents64"):
            mm = FD_TOKEN.match(args[0])
            if mm and mm.group(2) is not None:
                t.touch(unhex(mm.group(2)), True, "D", listed=True)
            else:
                t.problems.append("listing of an unnamed fd")
            continue
        if call in ("connect", "sendto", "sendmsg", "bind", "sendmmsg"):
            a = ",".join(args)
            if "sa_family=" not in a and "msg_name=" not in a:
                continue                                    # a connected socket or pipe, no address
            mm = re.search(r"sa_family=AF_UNIX, sun_path=" + HEX, a)
            if call == "connect" and mm and res.split()[:2] == ["-1", "ENOENT"]:
                t.touch(unhex(mm.group(1)), True, "absent"); continue   # e.g. nscd not running
            t.problems.append("network or socket use (%s)" % call); continue
        if call in ("symlink", "symlinkat"):
            a = args[1] if call == "symlink" else args[2]
            q = _str(t, a); q = _resolve(t, None if call == "symlink" else args[1], q, cur) if q is not None else None
            t.symlinks.append(q)
        if call in ("rename", "link", "symlink"):
            for a in (args[0:2] if call != "symlink" else args[1:2]):
                p = _str(t, a); p = _resolve(t, None, p, cur) if p is not None else None
                if p: t.writes.add(p)
            continue
        if call in ("renameat", "renameat2", "linkat", "symlinkat"):
            pairs = [(args[0], args[1]), (args[2], args[3])] if call != "symlinkat" else [(args[1], args[2])]
            for fd, a in pairs:
                p = _str(t, a); p = _resolve(t, fd, p, cur) if p is not None else None
                if p: t.writes.add(p)
            continue
        if call in READ_PATH0:
            p = _str(t, args[0])
            if p is None:
                continue
            p = _resolve(t, None, p, cur)
            if p is None:
                continue
            kind = READ_PATH0[call]
            if call == "open":
                kind = "w" if _writes(args[1]) else True
            if kind == "w":
                t.writes.add(p)
            else:
                t.touch(p, kind, observe(res, call, args))
                if call == "execve":
                    t.execs.append((p, cur, res.startswith("0")))
            continue
        if call in AT_CALLS:
            if call == "name_to_handle_at":
                t.problems.append("name_to_handle_at"); continue
            fd, p = args[0], _str(t, args[1])
            if call == "execveat":
                t.problems.append("execveat"); continue   # rare; fexecve's file has no name to check
            if p is None:
                if call == "utimensat":
                    continue                                 # futimens on an fd already opened for writing
                continue
            path = _resolve(t, fd, p, cur)
            if path is None:
                continue
            flags = ",".join(args[2:])
            if call == "openat2" and "RESOLVE_" in flags:
                # RESOLVE_IN_ROOT reads a different file than the path says; the other RESOLVE_ flags make the
                # result depend on symlinks along the path, which a followed state does not show
                t.problems.append("openat2 with %s" % ",".join(sorted(set(re.findall(r"RESOLVE_[A-Z_]+", flags)))))
                continue
            if call in ("mkdirat", "unlinkat", "fchmodat", "fchmodat2", "fchownat", "utimensat", "futimesat",
                        "mknodat") or (call in ("openat", "openat2") and _writes(flags)):
                t.writes.add(path); continue
            follow = "AT_SYMLINK_NOFOLLOW" not in flags and call != "readlinkat"
            if p == "" and "AT_EMPTY_PATH" in flags:
                continue                                     # fstat of an fd opened earlier (already recorded)
            t.touch(path, follow, observe(res, call, args))
            continue
        if call in IGNORED:
            continue
        t.problems.append("unhandled syscall %s" % call)


def _writes(flags):
    return bool(re.search(r"O_WRONLY|O_RDWR|O_CREAT|O_TRUNC|O_APPEND|O_TMPFILE", flags))


# ---------------------------------------------------------------- path states

class States:
    def __init__(self):
        self.memo = {}

    def state(self, path, follow, listed):
        try:   # the memo is keyed on the file's identity too, so a file that changes is hashed again
            x = os.stat(path) if follow in (True, "xattr") else os.lstat(path)
            sig = (x.st_dev, x.st_ino, x.st_size, x.st_mtime_ns, x.st_ctime_ns)
        except OSError:
            sig = None
        k = (path, follow, listed, sig)
        if k not in self.memo:
            self.memo[k] = self._state(path, follow, listed)
        return self.memo[k]

    @staticmethod
    def _state(path, follow, listed):
        if follow in ("xattr", "lxattr"):
            fl = follow == "xattr"
            try:
                names = sorted(os.listxattr(path, follow_symlinks=fl))
                return ["X", [[n, hashlib.sha256(os.getxattr(path, n, follow_symlinks=fl)).hexdigest()] for n in names]]
            except (FileNotFoundError, NotADirectoryError):
                return ["A"]
            except OSError as e:
                return ["E", errno.errorcode.get(e.errno, str(e.errno))]
        try:
            st = os.stat(path) if follow else os.lstat(path)
        except (FileNotFoundError, NotADirectoryError):
            return ["A"]
        except OSError as e:
            return ["E", errno.errorcode.get(e.errno, str(e.errno))]
        m = st.st_mode
        if stat.S_ISREG(m):
            h = hashlib.sha256()
            try:
                with open(path, "rb") as f:
                    for b in iter(lambda: f.read(1 << 20), b""):
                        h.update(b)
            except OSError as e:
                return ["E", errno.errorcode.get(e.errno, str(e.errno))]
            return ["F", stat.S_IMODE(m), h.hexdigest()]
        if stat.S_ISDIR(m):
            if not listed:
                return ["D", stat.S_IMODE(m)]
            try:   # each entry's type too: os.walk, glob and pytest take it from getdents (d_type), not a stat
                with os.scandir(path) as it:
                    names = sorted(e.name + "/" + ("L" if e.is_symlink() else "D" if e.is_dir(follow_symlinks=False)
                                                   else "F" if e.is_file(follow_symlinks=False) else "O") for e in it)
            except OSError as e:
                return ["E", errno.errorcode.get(e.errno, str(e.errno))]
            return ["D", stat.S_IMODE(m), hashlib.sha256("\0".join(names).encode("utf-8", "surrogateescape")).hexdigest()]
        if stat.S_ISLNK(m):
            return ["L", os.readlink(path)]
        if stat.S_ISCHR(m) or stat.S_ISBLK(m):
            return ["C", st.st_rdev]
        return ["O", stat.S_IFMT(m)]


def proc_ok(path):
    """Process-private /proc paths that say nothing about files: ignored. Anything else under a process's
    /proc folder (cwd, root, fd/N, map_files) could read files by another route: uncacheable."""
    m = re.match(r"^/proc/(self|thread-self|\d+)(/task/\d+)?(?:/(.*))?$", path)
    if not m:
        return None
    rest = m.group(3) or ""
    if rest in ("", "fd", "task") or rest.split("/")[0] in (
            "status", "stat", "statm", "maps", "smaps", "cmdline", "comm", "environ", "auxv", "limits",
            "cgroup", "mountinfo", "mounts", "exe", "oom_score_adj", "sched", "io", "attr", "fdinfo",
            "loginuid", "sessionid", "coredump_filter", "personality", "ns", "uid_map", "gid_map", "setgroups"):
        return True
    return False


# ---------------------------------------------------------------- keys and entries

def norm(s, job):
    """Job tree -> <REPO>, the rest of the job folder (scratch) -> <JOB>, the run folder -> <WORK>."""
    for real, ph in ((job["tree"], "<REPO>"), (job["job"], "<JOB>"), (job["work"], "<WORK>")):
        s = s.replace(real.rstrip("/"), ph)
    return s


def denorm(s, job):
    """<REPO> is read in the run's untouched reference checkout (job["repo"]), never in a job's own tree."""
    for real, ph in ((job["repo"], "<REPO>"), (job["job"], "<JOB>"), (job["work"], "<WORK>")):
        s = s.replace(ph, real.rstrip("/"))
    return s


def strace_version():
    try:
        return subprocess.run(["strace", "-V"], capture_output=True, text=True).stdout.splitlines()[0]
    except (OSError, IndexError):
        return "none"


def cpu_id(path="/proc/cpuinfo"):
    """sha256 of the CPU's model and feature lines (first of each): BLAS and numpy pick their kernels from cpuid,
    which no trace shows, so a PASS earned on one CPU is not reused on another."""
    want = ("model name", "flags", "Features", "CPU implementer", "CPU architecture", "CPU variant", "CPU part")
    got = {}
    try:
        for ln in open(path, encoding="utf-8", errors="replace"):
            k, _, v = ln.partition(":")
            k = k.strip()
            if k in want and k not in got:
                got[k] = v.strip()
    except OSError:
        pass
    return hashlib.sha256(json.dumps(sorted(got.items())).encode()).hexdigest()


def key_of(job, sv):
    k = {"v": VERSION, "cmd": norm(job["cmd"], job), "env": sorted((a, norm(b, job)) for a, b in job["env"].items()),
         "uid": os.getuid(), "gid": os.getgid(), "kernel": os.uname().release, "machine": os.uname().machine,
         "cpu": cpu_id(), "strace": sv}
    return hashlib.sha256(json.dumps(k, sort_keys=True).encode()).hexdigest()


def canon(body):
    return json.dumps(body, sort_keys=True, separators=(",", ":"))


def entries(cache, key):
    d = os.path.join(cache, key[:2], key)
    if not os.path.isdir(d):
        return []
    fs = [os.path.join(d, f) for f in os.listdir(d) if f.endswith(".json")]
    return sorted(fs, key=lambda f: os.stat(f).st_mtime, reverse=True)


def load(path, key):
    """The entry's body, or None (and the file is removed) if it is damaged."""
    try:
        doc = json.load(open(path, encoding="utf-8"))
        body = doc["body"]
        ok = (hashlib.sha256(canon(body).encode()).hexdigest() == doc["sha256"] and body["key"] == key
              and body["v"] == VERSION and os.path.basename(path) == doc["sha256"] + ".json")
    except (OSError, ValueError, KeyError, TypeError):
        ok = False
    if not ok:
        print("premerge cache: ignoring and removing a damaged entry %s" % path)
        try:
            os.remove(path)
        except OSError:
            pass
        return None
    return body


def lookup(cache, jobs):
    sv = strace_version()
    st = States()
    for job in jobs:
        if not job.get("trace"):
            continue          # an untraced job is never stored, so never looked up either
        key = key_of(job, sv)
        for f in entries(cache, key):
            body = load(f, key)
            if body is None:
                continue
            if time.time() - body["created"] > MAX_AGE_S:
                continue
            if all(st.state(denorm(p, job), fo, li) == s for p, fo, li, s in body["inputs"]):
                with open(job["out"] + ".hit", "w") as fh:
                    json.dump({"entry": os.path.basename(f)[:12], "sha": body["sha"], "pr": body["pr"],
                               "created": body["created_iso"], "inputs": len(body["inputs"])}, fh)
                os.utime(f)                                   # most recently useful first
                break


def classify(job, tr, st=None):
    """(inputs, None) when the job's PASS can be stored, else (None, reason).

    Each job runs in its own checkout (job["tree"]) of the commit under test, which nothing else touches. A path
    in that tree is recorded with its state in the reference checkout (job["repo"], identical at the start and
    untouched by any job): that is what the job saw before its own writes, and what it saw after them follows
    from what it saw before. Every touched tree path counts, written or read, so the record is a superset of the
    job's real inputs. A path outside the tree is recorded with its state now, and only if it did not change
    while the job ran (ctime) and agrees with what strace saw."""
    if tr.problems:
        return None, tr.problems[0]
    tree, jobdir = job["tree"].rstrip("/"), job["job"].rstrip("/")
    inside = lambda p: p == tree or p.startswith(tree + "/")
    # ".." inside the job's folder is resolved by text: nothing there is a symlink (the checkout has none, checked
    # below, and a job that makes one is uncacheable), so the text and the kernel agree.
    links_in_tree = any(q is None or q == tree or q.startswith(tree + "/") for q in tr.symlinks)
    links_elsewhere = any(q is None or (q.startswith(jobdir + "/") and not q.startswith(tree + "/")) for q in tr.symlinks)
    if links_in_tree:
        return None, "makes a symlink in its checkout"

    prefixes = set()   # every folder a ".." steps out of: the kernel needed it to be a folder, not a link

    def clean(p):
        if (p == jobdir or p.startswith(jobdir + "/")) and ".." in p.split("/"):
            if inside(p) or not links_elsewhere:
                parts = p.split("/")
                for k in range(1, len(parts)):
                    if parts[k] == "..":
                        pre = os.path.normpath("/".join(parts[:k]))
                        if inside(pre):
                            prefixes.add(pre)
                return os.path.normpath(p)
        return p
    writes = {clean(w) for w in tr.writes}
    ins = {}
    for (q, f), e in tr.inputs.items():
        t = ins.setdefault((clean(q), f), {"list": False, "obs": set()})
        t["list"] |= e["list"]; t["obs"] |= e["obs"]
    # The kernel loads a #! interpreter and an ELF's PT_INTERP (ld.so) without a traced call: add them as inputs.
    real = lambda x: denorm(norm(clean(x), job), job) if inside(clean(x)) else x
    for p, cwd, ran in tr.execs:
        p = clean(p)
        if p in writes or ((p == jobdir or p.startswith(jobdir + "/")) and not inside(p)):
            return None, "runs a file it wrote itself: %s" % norm(p, job)
        if ran and not os.path.isfile(real(p)):
            return None, "ran a file that is not there now: %s" % norm(p, job)
        try:
            chain = interpreters(p, cwd, real)
        except ValueError as e:
            return None, "%s: %s" % (e, norm(p, job))
        for q in chain:
            q = clean(q)
            if (q == jobdir or q.startswith(jobdir + "/")) and not inside(q):
                return None, "an interpreter in its own folder: %s" % norm(q, job)
            if q in writes:
                return None, "runs an interpreter it wrote itself: %s" % norm(q, job)
            ins.setdefault((q, True), {"list": False, "obs": set()})
    for pre in prefixes:
        ins.setdefault((pre, False), {"list": False, "obs": set()})
    if any(".." in p.split("/") and (p == jobdir or p.startswith(jobdir + "/")) for p in list(writes) + [q for q, _ in ins]):
        return None, "a path with .. in the job's folder"
    gitdir = tree + "/.git"
    for p in writes:
        if p == gitdir or p.startswith(gitdir + "/"):
            return None, "writes git metadata"
    for (p, f), e in ins.items():
        if p.startswith(gitdir + "/") and e["obs"] == {"absent"} and not e["list"]:
            continue        # a probe for a name git never makes (pytest looks for .git/pyvenv.cfg): checked below
        if p.startswith(gitdir + "/") or (p == gitdir and (e["list"] or f in ("xattr", "lxattr"))):
            return None, "reads git metadata (the history is an input)"
    touched = {}
    for w in sorted(writes):
        if inside(w):
            touched[(w, False)] = {"list": False, "obs": set()}
            continue
        if w == jobdir or w.startswith(jobdir + "/") or w in ("/dev/null", "/dev/tty", "/dev/stdout", "/dev/stderr"):
            continue
        return None, "writes outside its own folder: %s" % norm(w, job)
    for k, e in ins.items():
        t = touched.setdefault(k, {"list": False, "obs": set()})
        t["list"] |= e["list"]
        t["obs"] |= e["obs"]
    st = st or States()
    inputs = []
    for (p, follow), e in sorted(touched.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        if inside(p):
            n = norm(p, job)
            s = st.state(denorm(n, job), follow, e["list"])
            if p.startswith(gitdir + "/") and s != ["A"]:
                return None, "a git metadata probe the reference does not answer the same way: %s" % n
            inputs.append([n, follow, e["list"], s])
            continue
        if p == jobdir or p.startswith(jobdir + "/"):
            continue
        pk = proc_ok(p)
        if pk:
            continue
        if pk is False:
            return None, "reads a process path that can reach files: %s" % p
        sf = follow in (True, "xattr")
        try:
            before = os.stat(p) if sf else os.lstat(p)
        except OSError:
            before = None
        s = st.state(p, follow, e["list"])
        try:
            after = os.stat(p) if sf else os.lstat(p)
        except OSError:
            after = None
        sig = lambda x: x and (x.st_dev, x.st_ino, x.st_size, x.st_mtime_ns, x.st_ctime_ns)
        if sig(before) != sig(after):
            return None, "input changed while recording: %s" % norm(p, job)
        if s[0] in ("F", "L", "X") or (s[0] == "D" and len(s) == 3):
            if after.st_ctime_ns >= job["start_ns"] - MARGIN_NS:
                return None, "input changed during the job: %s" % norm(p, job)
        for o in e["obs"]:
            if (o == "absent") != (s[0] == "A") or (o in "DFLC" and len(o) == 1 and s[0] != o):
                return None, "trace and file disagree: %s" % norm(p, job)
        inputs.append([norm(p, job), follow, e["list"], s])
    return inputs, None


def interpreters(path, cwd, real=lambda x: x, depth=0):
    """The files the kernel itself opens to run `path`: a #! interpreter (recursively) and an ELF PT_INTERP.
    A file it cannot read was not run (the exec failed); a format it does not know raises ValueError."""
    if depth > 4:
        raise ValueError("#! chain too deep")
    try:
        with open(real(path), "rb") as f:
            head = f.read(256)
            if head[:4] == b"\x7fELF":
                return _elf_interp(f, head)
    except (FileNotFoundError, NotADirectoryError, IsADirectoryError, PermissionError):
        return []
    if head[:2] == b"#!":
        if b"\n" not in head:
            raise ValueError("#! line longer than the kernel reads")
        line = head[2:head.index(b"\n")].lstrip(b" \t").split()
        if not line:
            raise ValueError("empty #! line")
        q = os.fsdecode(line[0])
        if not q.startswith("/"):
            if cwd is None:
                raise ValueError("relative #! interpreter with an unknown cwd")
            q = cwd.rstrip("/") + "/" + q
        return [q] + interpreters(q, cwd, real, depth + 1)
    if not head:
        return []
    raise ValueError("runs a file that is neither #! nor ELF (binfmt_misc)")


def _elf_interp(f, head):
    if len(head) < 64 or head[4] not in (1, 2) or head[5] not in (1, 2):
        raise ValueError("unreadable ELF header")
    e = "<" if head[5] == 1 else ">"
    if head[4] == 2:
        phoff, = struct.unpack_from(e + "Q", head, 32); phentsize, phnum = struct.unpack_from(e + "HH", head, 54)
    else:
        phoff, = struct.unpack_from(e + "I", head, 28); phentsize, phnum = struct.unpack_from(e + "HH", head, 42)
    for k in range(phnum):
        f.seek(phoff + k * phentsize); ph = f.read(phentsize)
        if len(ph) < phentsize:
            raise ValueError("unreadable ELF program header")
        if struct.unpack_from(e + "I", ph, 0)[0] != 3:            # PT_INTERP
            continue
        if head[4] == 2:
            off, = struct.unpack_from(e + "Q", ph, 8); size, = struct.unpack_from(e + "Q", ph, 32)
        else:
            off, = struct.unpack_from(e + "I", ph, 4); size, = struct.unpack_from(e + "I", ph, 16)
        f.seek(off); q = f.read(size).split(b"\0")[0]
        if not q.startswith(b"/"):
            raise ValueError("relative ELF interpreter")
        return [os.fsdecode(q)]
    return []


def reference_clean(repo):
    """The reference checkout is untouched and holds no symlink (so ".." in a job's tree resolves by text)."""
    r = subprocess.run(["git", "-C", repo, "status", "--porcelain", "--ignored", "--untracked-files=all"],
                       capture_output=True, text=True)
    ls = subprocess.run(["git", "-C", repo, "ls-files", "-s"], capture_output=True, text=True)
    return (r.returncode == 0 and r.stdout == "" and ls.returncode == 0
            and not any(l.startswith("120000 ") for l in ls.stdout.splitlines()))


def record(cache, jobs, sha, pr):
    sv = strace_version()
    stored = 0
    st = States()      # one memo for the whole run: each library file is hashed once, not once per job
    if jobs and not reference_clean(jobs[0]["repo"]):
        print("premerge cache: the reference checkout changed during the run or holds a symlink; nothing stored")
        return
    for job in jobs:
        if job.get("trace") is None or job["rc"] != 0 or job["partial"]:
            continue
        tr = parse(job["trace"], job["tree"])
        inputs, why = classify(job, tr, st)
        if inputs is None:
            print("premerge cache: not stored  %-60s %s" % (job["name"][:60], why))
            continue
        # inside the clone first: those are what usually differ between commits
        inputs.sort(key=lambda x: (not x[0].startswith("<REPO>/") or x[0].startswith("<REPO>/.git/"), x[0]))
        key = key_of(job, sv)
        now = time.time()
        body = {"v": VERSION, "key": key, "cmd": norm(job["cmd"], job), "sha": sha, "pr": pr, "created": now,
                "created_iso": time.strftime("%Y-%m-%dT%H:%M:%S%z", time.localtime(now)),
                "seconds": job.get("seconds"), "inputs": inputs}
        c = canon(body)
        h = hashlib.sha256(c.encode()).hexdigest()
        d = os.path.join(cache, key[:2], key)
        os.makedirs(d, exist_ok=True)
        tmp = os.path.join(d, ".%s.%d.tmp" % (h, os.getpid()))
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"body": body, "sha256": h}))
        os.replace(tmp, os.path.join(d, h + ".json"))
        stored += 1
        for old in entries(cache, key)[KEEP_PER_KEY:]:
            os.remove(old)
    print("premerge cache: stored %d new entries" % stored)


def main(argv):
    if len(argv) != 3 or argv[0] not in ("lookup", "record"):
        print(__doc__); return 2
    cache, jobs = argv[1], [json.loads(l) for l in open(argv[2]) if l.strip()]
    os.makedirs(cache, exist_ok=True)
    if argv[0] == "lookup":
        lookup(cache, jobs)
    else:
        record(cache, jobs, os.environ.get("GTAO_CACHE_SHA", ""), os.environ.get("GTAO_CACHE_PR", ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
