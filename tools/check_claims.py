#!/usr/bin/env python3
"""Headline-claim check for the GTAO repository (stdlib only).

The canonical statuses live in the headline ledger of
measurement/CLAIM_MAP_v2.md (between the ledger markers). No other page copies
them: README.md, CORE.md and THEORY.md carry a one-line link to that ledger
instead of a claims view. This script fails when a page carries a claims view
or a front page lacks the link, when a cited source or review path is missing, when an edge is invalid,
when a front page states a headline status the ledger does not, when the
hypothesis sentence changes, or when a page claims Lean coverage the ledger
does not give.

Run from the repo root:  python3 tools/check_claims.py
Exit 0 = no FAIL. A local pass is not a server-side publication gate.
"""
from __future__ import annotations

import glob
import os
import re
import sys

from work_registers import HIST_BLOCK, work_lines

import gate  # one sentence: CORE.md:7 is gate.HYPOTHESIS_LINE; this is that line without the bold marks
HYPOTHESIS = gate.HYPOTHESIS_LINE.strip("*")
LEGACY_HYPOTHESIS = gate.LEGACY_HYPOTHESIS_LINE.strip("*")  # frozen pages keep the wording they were written with
HYP_FILES = [
    "README.md",
    "CORE.md",
]
LEGACY_HYP_FILES = [
    "THEORY.md",
    "theory/COADAPTATION.md",
    "theory/GROWTH_BRIDGE.md",
    "theory/FEEDBACK_FLOOR_2026-11-23.md",
    "theory/swarm/SWARM_RULE.md",
    "theory/AREA_LAW_PROBE_2026-11-23.md",
]
FRONT = ["README.md", "CORE.md"]  # THEORY.md is frozen and keeps LEGACY_HYPOTHESIS
# Claims views are retired (25 November 2026): each front page carries a one-line link to the ledger instead.
LINK_FILES = ["README.md", "CORE.md", "THEORY.md"]
LINK_RX = re.compile(r"\[`?measurement/CLAIM_MAP_v2\.md`?\]\(measurement/CLAIM_MAP_v2\.md\)")
STATUSES = {
    "proved-in-model",
    "known",
    "open",
    "conjecture",
    "hypothesis",
    "false",
    "synthesis",
    "interpretation",
    "estimated",
}
# A row whose plain text calls itself an estimate carries the status `estimated`, and an `estimated` row states its
# uncertainty (a standard error, an interval, a band, or a count such as 3/8). Before 27 Nov such rows were `open`.
ESTIMATE_PLAIN = re.compile(r"\b(?:Monte Carlo|[Ss]imulation|[Mm]easured)\s+estimate\b|\bestimate,? not a proof\b")
UNCERTAINTY = re.compile(r"\bSE\b|±|\binterval\b|\bband\b|\b\d+/\d+\b|\bCI\b")
EDGE_KINDS = {"proved", "known", "interpretation", "open", "conjecture"}
LEDGER_BEGIN = "<!-- headline-ledger:begin -->"
LEDGER_END = "<!-- headline-ledger:end -->"
RULES_BEGIN = "<!-- claim-rules:begin -->"
RULES_END = "<!-- claim-rules:end -->"
VIEW_BEGIN = "<!-- claims-view:begin -->"
VIEW_END = "<!-- claims-view:end -->"
LEAN_OVERCLAIM = re.compile(
    r"whole physical theorem is formalized|all of the physics is formalized|"
    r"every heat floor is formalized|the physical argument as a whole is formalized",
    re.I,
)
UNMANAGED = re.compile(
    r"\b(T\d{2,}|CX\d+|CT\d{2}|CA\d+|F\d+|CL\d{2}|BICAUSAL|IP5)\b"
    r"[^.\n]{0,100}\b(PROVED|OPEN|CONJECTURE)\b"
)
ROW_ID = re.compile(r"^\| ([A-Za-z][A-Za-z0-9-]*) \|")
CLAIM_ROW = re.compile(r"^\| ((?:[A-Z]{1,2}\d+[′']?[a-z]?)) \|")
GAP_ID = re.compile(r"^\| ([A-Z][A-Z0-9-]*) \|")


def repo_root():
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(root, path):
    with open(os.path.join(root, path), encoding="utf-8") as fh:
        return fh.read()


def split_cells(line):
    parts = re.split(r"(?<!\\)\|", line.strip())
    if line.strip().startswith("|"):
        parts = parts[1:]
    if line.strip().endswith("|") and not line.strip().endswith("\\|"):
        parts = parts[:-1]
    return [p.strip() for p in parts]


def parse_ledger(text):
    """Return (rows, rules, errors) from a CLAIM_MAP document."""
    errors = []
    if LEDGER_BEGIN not in text or LEDGER_END not in text:
        return [], [], ["claims: headline ledger markers missing"]
    block = text.split(LEDGER_BEGIN, 1)[1].split(LEDGER_END, 1)[0]
    rows = []
    header = None
    for line in block.splitlines():
        if not line.startswith("|"):
            continue
        cells = split_cells(line)
        if header is None:
            header = cells
            continue
        if set(cells) <= {"---", ":---", "---:"} or all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        if len(cells) != len(header):
            errors.append("claims: ledger row has %d cells, header %d (%s)" % (len(cells), len(header), cells[0] if cells else "?"))
            continue
        row = dict(zip(header, cells))
        rows.append(row)
    if not rows:
        errors.append("claims: headline ledger has no rows")
    seen = set()
    for row in rows:
        ident = row.get("id", "")
        if not ident or ident in seen:
            errors.append("claims: duplicate or blank ledger id %r" % ident)
        seen.add(ident)
        if row.get("status") not in STATUSES:
            errors.append("claims: %s has status %r" % (ident, row.get("status")))
        if ESTIMATE_PLAIN.search(row.get("plain", "")) and row.get("status") != "estimated":
            errors.append("claims: %s calls itself an estimate but has status %r; use `estimated`" % (ident, row.get("status")))
        if row.get("status") == "estimated" and not UNCERTAINTY.search(row.get("plain", "")):
            errors.append("claims: %s is `estimated` but its plain text states no uncertainty (SE, interval, band or k/n)" % ident)
        if not row.get("source") or not row.get("anchor") or not row.get("plain"):
            errors.append("claims: %s missing plain, source, or anchor" % ident)
    rules = []
    if RULES_BEGIN not in text or RULES_END not in text:
        errors.append("claims: claim-rules markers missing")
    else:
        rblock = text.split(RULES_BEGIN, 1)[1].split(RULES_END, 1)[0]
        for line in rblock.splitlines():
            line = line.strip()
            if not line or line.startswith("<!--"):
                continue
            parts = line.split(" ", 2)
            if len(parts) < 3 or parts[0] not in {"must", "forbid", "must-near", "forbid-near"}:
                errors.append("claims: bad rule %r" % line[:80])
                continue
            if parts[0].endswith("-near"):
                bits = parts[2].split(" ", 1)
                if len(bits) != 2:
                    errors.append("claims: bad near-rule %r" % line[:80])
                    continue
                rules.append((parts[0], parts[1], bits[0], bits[1]))
            else:
                rules.append((parts[0], parts[1], None, parts[2]))
    return rows, rules, errors


def strip_view(text):
    return re.sub(
        re.escape(VIEW_BEGIN) + r".*?" + re.escape(VIEW_END),
        "",
        text,
        flags=re.S,
    )


def claim_ids(text):
    ids = set()
    # Count only the lettered claim sections, not the headline ledger.
    if LEDGER_BEGIN in text:
        text = text.split(LEDGER_BEGIN, 1)[0]
    for line in text.splitlines():
        m = CLAIM_ROW.match(line)
        if m:
            ids.add(m.group(1))
    return ids


def paragraphs_with(text, ident):
    """Lines that name ident. These pages put one claim on one long line."""
    body = strip_view(text)
    rx = re.compile(r"(?<![A-Za-z0-9-])" + re.escape(ident) + r"(?![A-Za-z0-9-])")
    return [ln for ln in body.splitlines() if rx.search(ln)]


def check_sources(rows, root):
    errors = []
    lean_tree = os.path.isdir(os.path.join(root, "formal", "lean", "GTAO"))
    for row in rows:
        ident = row["id"]
        src = row["source"]
        m = re.match(r"^([^:]+):(\d+)(?:-(\d+))?$", src)
        if not m:
            errors.append("claims: %s source %r is not path:line" % (ident, src))
            continue
        path, start, end = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
        full = os.path.join(root, path)
        if not os.path.isfile(full):
            errors.append("claims: source missing %s (%s)" % (path, ident))
            continue
        lines = read(root, path).splitlines()
        if start < 1 or end > len(lines) or end < start:
            errors.append("claims: %s source range %s outside %s (%d lines)" % (ident, src, path, len(lines)))
            continue
        chunk = "\n".join(lines[start - 1:end])
        if row["anchor"] not in chunk:
            errors.append("claims: %s anchor not in %s" % (ident, src))
        lean = row.get("lean", "")
        if re.search(r"\b(1185|whole|entire physics|all heat floors)\b", lean, re.I):
            errors.append("claims: %s lean cell treats an aggregate or a whole-physics claim as coverage" % ident)
        for lp in re.findall(r"formal/lean/\S+?\.lean", lean):
            if lean_tree and not os.path.isfile(os.path.join(root, lp)):
                errors.append("claims: %s lean path missing %s" % (ident, lp))
        for rp in re.findall(r"`([^`]+)`", row.get("review", "")):
            if "/" not in rp:
                continue
            if not os.path.isfile(os.path.join(root, rp)):
                errors.append("claims: review path missing %s (%s)" % (rp, ident))
    return errors


def check_edges(rows, known):
    errors = []
    ids = {r["id"] for r in rows}
    for row in rows:
        raw = row.get("connects", "").strip()
        if raw in {"", "-"}:
            errors.append("claims: %s has no connects edge" % row["id"])
            continue
        for edge in raw.split(";"):
            edge = edge.strip()
            if ":" not in edge:
                errors.append("claims: edge %r on %s" % (edge, row["id"]))
                continue
            target, kind = edge.split(":", 1)
            if kind not in EDGE_KINDS:
                errors.append("claims: edge %s has kind %r" % (row["id"], kind))
            if target not in ids and target not in known:
                errors.append("claims: edge %s -> %s is not a ledger or claim-map id" % (row["id"], target))
    return errors


def check_views(rows, root):
    """No page carries a claims view; each front page links to the ledger instead."""
    errors = []
    pages = set(LINK_FILES) | set(direction_pages(root)) | {p for p in glob.glob("**/*.md", root_dir=root, recursive=True)
                                                           if not p.startswith(("records/reviews/", "records/prereg/"))}
    for path in sorted(pages):
        if os.path.isfile(os.path.join(root, path)) and VIEW_BEGIN in read(root, path):
            errors.append("claims: %s carries a claims view; link to measurement/CLAIM_MAP_v2.md instead" % path)
    for path in LINK_FILES:
        if not os.path.isfile(os.path.join(root, path)):
            errors.append("claims: front page missing %s" % path)
        elif not LINK_RX.search(read(root, path)):
            errors.append("claims: %s lacks the one-line link to measurement/CLAIM_MAP_v2.md" % path)
    return errors


def check_rules(rules, rows, root):
    errors = []
    ids = {r["id"] for r in rows}
    by_id = {r["id"]: r for r in rows}
    for kind, path, ident, phrase in rules:
        full = os.path.join(root, path)
        if not os.path.isfile(full):
            errors.append("claims: rule file missing %s" % path)
            continue
        text = strip_view(read(root, path))
        if ident:
            if ident not in ids:
                errors.append("claims: rule names unknown id %s" % ident)
                continue
            windows = paragraphs_with(read(root, path), ident)
            hit = any(phrase in w for w in windows)
            if kind == "must-near" and not hit:
                errors.append("claims: mismatch %s prose lacks %r near %s" % (path, phrase, ident))
            if kind == "forbid-near" and hit:
                errors.append("claims: mismatch %s prose has %r near %s" % (path, phrase, ident))
            # Status word in the same paragraph must not fight the ledger.
            status = by_id[ident]["status"]
            for w in windows:
                if status == "open" and re.search(r"\bPROVED\b", w) and not re.search(r"\bnot\b[^.]{0,40}\bPROVED\b|no\b[^.]{0,40}\bPROVED\b", w):
                    errors.append("claims: mismatch %s says PROVED near open %s" % (path, ident))
                if status == "proved-in-model" and re.search(r"not worked out|remains open", w) and not re.search(
                    r"beyond|outside those|applying|joined|general case|still open|not worked out\. OPEN", w
                ):
                    errors.append("claims: mismatch %s undersells proved %s" % (path, ident))
        else:
            hit = phrase in text
            if kind == "must" and not hit:
                errors.append("claims: mismatch %s lacks %r" % (path, phrase))
            if kind == "forbid" and hit:
                errors.append("claims: mismatch %s has %r" % (path, phrase))
    return errors


def check_hypothesis(root):
    errors = []
    for path in HYP_FILES:
        full = os.path.join(root, path)
        if not os.path.isfile(full):
            continue
        if HYPOTHESIS not in read(root, path):
            errors.append("claims: hypothesis sentence changed or missing in %s" % path)
    for path in LEGACY_HYP_FILES:
        full = os.path.join(root, path)
        if os.path.isfile(full) and LEGACY_HYPOTHESIS not in read(root, path):
            errors.append("claims: legacy hypothesis sentence changed or missing in frozen page %s" % path)
    for path in FRONT:
        full = os.path.join(root, path)
        if os.path.isfile(full) and HYPOTHESIS not in read(root, path):
            errors.append("claims: hypothesis sentence changed or missing in %s" % path)
    # A line that states the hypothesis, marked by "(hypothesis):", must carry the CORE.md:7 sentence.
    # A label that names "(hypothesis)" without the colon is not that sentence.
    import check_consistency
    mark = "(hypothesis):"
    for path in check_consistency.MAINTAINED_DOCS:
        full = os.path.join(root, path)
        if not os.path.isfile(full):
            continue
        for ln, line in enumerate(read(root, path).splitlines(), 1):
            if mark in line and HYPOTHESIS not in line and LEGACY_HYPOTHESIS not in line:
                errors.append("claims: hypothesis sentence altered or incomplete in %s:%d" % (path, ln))
    return errors


def check_unmanaged(rows, root, known):
    errors = []
    ids = {r["id"] for r in rows} | set(known)
    for path in FRONT:
        full = os.path.join(root, path)
        if not os.path.isfile(full):
            continue
        body = strip_view(read(root, path))
        if path == "THEORY.md" and "## Appendix C" in body:
            body = body.split("## Appendix C", 1)[0]
        if LEAN_OVERCLAIM.search(body):
            errors.append("claims: lean overclaim in %s" % path)
        for m in UNMANAGED.finditer(body):
            ident = m.group(1)
            if ident not in ids:
                errors.append("claims: unmanaged headline %s in %s" % (ident, path))
    return errors


# ------------------------------------------------------------------ direction (README.md, Ranked gaps)
PARKED_IDS = {"DATA-ONE", "RS-SCREEN"}
REAL_IDS = re.compile(r"(?<![A-Za-z0-9-])(DATA-ONE|RS-SCREEN)(?![A-Za-z0-9])")
ORDER = re.compile(r"\brank(?:ed)?\s*\d|\bnext\b|\bthen\b|\bqueued?\b|\bpriority\b|\bin parallel\b|\bbest (?:two|one|candidates?)\b"
                   r"|^\s*\d+\.\s", re.I)
REAL_WORK = re.compile(r"\breal(?:-world)?\b[^.\n]{0,40}\b(?:systems?|data|tests?)\b|\bLevel 2\b|\bfield tests?\b", re.I)
PARKED_OK = re.compile(r"\bparked\b|\bnot ranked\b|\bdownstream\b", re.I)
DIRECTION_LINE = re.compile(r"^\*\*Direction \([^)]*\d{4}\):\*\*", re.M)


def ranked_section(text):
    m = re.search(r"^## Ranked gaps.*", text, re.M | re.S)
    return m.group(0).split("\n## ", 1)[0] if m else None


def direction_pages(root):
    import check_consistency
    pages = {p for p in check_consistency.MAINTAINED_DOCS + ["formal/lean/README.md"] if os.path.isfile(os.path.join(root, p))}
    pages |= set(glob.glob("*.md", root_dir=root)) | {"process/" + p for p in glob.glob("*.md", root_dir=os.path.join(root, "process"))}
    pages |= {p for p in glob.glob("theory/*.md", root_dir=root)}
    return sorted(p for p in pages if p not in ("CORE.md", "THEORY.md"))  # these two carry the claims link; the direction line stays on README.md


def check_direction(root):
    errors = []
    if not os.path.isfile(os.path.join(root, "README.md")):
        return ["direction: README.md missing"]
    text = read(root, "README.md")
    sec = ranked_section(text)
    if sec is None:
        return ["direction: README.md has no '## Ranked gaps' section"]
    # The direction line has one hand-kept copy: README.md.
    copies = [(p, ln) for p in sorted(set(direction_pages(root)) | {"CORE.md", "THEORY.md"})
              if os.path.isfile(os.path.join(root, p))
              for ln, line in enumerate(read(root, p).split("\n"), 1) if DIRECTION_LINE.match(line)]
    if not any(p == "README.md" for p, _ln in copies):
        errors.append("direction: README.md has no dated '**Direction (..., YYYY):**' line")
    if len(copies) > 1:
        errors.append("direction: the direction line has %d copies (%s); keep one, in README.md"
                      % (len(copies), ", ".join("%s:%d" % c for c in copies)))
    rows = [split_cells(l) for l in sec.splitlines() if GAP_ID.match(l) and not l.startswith("| ID ")]
    if not rows:
        errors.append("direction: README.md Ranked gaps has no rows")
    ranked = sorted((int(c[1]), c) for c in rows if len(c) >= 5 and c[1].isdigit())
    for c in rows:
        ident, rank, tag = c[0], c[1] if len(c) > 1 else "", c[2] if len(c) > 2 else ""
        if rank != "parked" and not rank.isdigit():
            errors.append("direction: %s has rank %r; a rank is a number or 'parked'" % (ident, rank))
        if rank.isdigit() and (ident in PARKED_IDS or tag == "data"):
            errors.append("direction: %s is parked work (tag %s) but has rank %s" % (ident, tag, rank))
        if rank == "parked" and not (re.search(r"\bRestart:", c[-1]) and re.search(r"\bdecider:\s*\w", c[-1], re.I)):
            errors.append("direction: parked row %s needs 'Restart: ...' and 'decider: ...'" % ident)
    for ident in PARKED_IDS - {c[0] for c in rows if len(c) > 1 and c[1] == "parked"}:
        errors.append("direction: %s must stay in README.md Ranked gaps as parked" % ident)
    if ranked and ranked[0][1][2] != "math":
        errors.append("direction: rank 1 (%s) is tagged %s, not math" % (ranked[0][1][0], ranked[0][1][2]))
    # no other page ranks or orders real-system work
    for path in direction_pages(root):
        body = read(root, path)
        if path == "README.md":
            body = body.replace(sec, "\n" * sec.count("\n"))
        for ln, line in enumerate(body.split("\n"), 1):
            if line.startswith("|") and not REAL_IDS.search(line.split("|")[1] if line.count("|") > 1 else ""):
                cells = line
            else:
                cells = line
            if PARKED_OK.search(cells):
                continue
            if (REAL_IDS.search(cells) and ORDER.search(cells)) or (re.search(r"\bin parallel\b", cells, re.I) and REAL_WORK.search(cells)):
                errors.append("direction: %s:%d orders real-system work outside README.md Ranked gaps: %s"
                              % (path, ln, cells.strip()[:120]))
    return errors


# ------------------------------------------------------------------ work rows have one home (README.md)
def work_ids(root):
    """IDs in the README's ranked and unranked work registers, not dated decisions."""
    text = read(root, "README.md") if os.path.isfile(os.path.join(root, "README.md")) else ""
    ids = set()
    for line in work_lines(text):
        cells = split_cells(line) if line.startswith("|") else []
        if cells and cells[0] and cells[0] != "ID" and not set(cells[0]) <= set("-: "):
            ids.add(cells[0].strip("*` "))
    return ids


def check_work_rows(root):
    """A README work row ID used as a table row or an ordered-list item on another page fails.
    measurement/CLAIM_MAP_v2.md and THEORY.md Appendix C are exempt: they index claim statuses under the
    same IDs, not work."""
    ids = work_ids(root)
    if not ids:
        return []
    alt = "|".join(sorted(map(re.escape, ids), key=len, reverse=True))
    row = re.compile(r"^\|\s*[*`]*(%s)[*`]*\s*\|" % alt)
    # an ordered item that names the ID as its label: "3. **T40**", "3. T40:", "3. **T40 —", "1. **BICAUSAL.**"
    item = re.compile(r"^\s*\d+[.)]\s+[*`]*(%s)(?:[*`.]+|\s*[:|\u2014\u2013]|\s+-\s)" % alt)
    errors = []
    pages = sorted((set(direction_pages(root)) | {"CORE.md", "THEORY.md"}) - {"README.md", "measurement/CLAIM_MAP_v2.md"})
    for path in pages:
        if not os.path.isfile(os.path.join(root, path)):
            continue
        body = HIST_BLOCK.sub(lambda m: "\n" * m.group(0).count("\n"), read(root, path))
        if path == "THEORY.md" and "## Appendix C" in body:
            body = body.split("## Appendix C", 1)[0]  # Appendix C indexes claim statuses, like the ledger
        for ln, line in enumerate(body.split("\n"), 1):
            m = row.match(line) or item.match(line)
            if m:
                errors.append("work rows: %s:%d lists README work row %s; README.md holds it" % (path, ln, m.group(1)))
    return errors


# ------------------------------------------------------------------ summaries
SURFACE = {
    "proved-in-model": r"proved-in-model|PROVED \(in-model\)|proved \(in-model\)|proved in-model|proved in (?:the |a )?models?"
                       r"|proved in (?:its|their|the) (?:named |stated )?class(?:es)?",
    "known": r"known", "open": r"open", "false": r"false", "hypothesis": r"hypothesis",
    "interpretation": r"interpretation", "conjecture": r"conjecture", "synthesis": r"synthesis",
}
# A claim is judged when a status or outcome phrase follows its ID in the same clause ("T61 holds", "T49 stays open").
JUDGE_NEAR = re.compile(r"^[^.;]{0,50}?\b(?:(?:is|are|was|were|stays?|remains?|becomes?|became|now|still)\s+(?:now\s+|still\s+|only\s+)?"
                        r"(?:proved|proven|open|known|false|true|settled|established|refuted|confirmed|falsified|wrong|correct|"
                        r"shown|closed)|holds|fails|failed|works|survives|survived)\b", re.I)
WHOLE = [
    re.compile(r"\b(?:the|this|our|GTAO(?:'s)?)\s+theory\s+(?:is|was|looks|seems|appears|has been|stands|holds up)\b[^.\n]{0,60}?"
               r"\b(?:promising|strong|stronger|weak|weaker|wrong|right|correct|true|false|confirmed|refuted|validated|"
               r"vindicated|falsified|on track|in trouble|working|failing|broken|sound|successful|a success|a failure|"
               r"good|bad|robust|fragile|universal|supported|unsupported)\b", re.I),
    re.compile(r"\b(?:the|this|our|GTAO(?:'s)?)\s+theory\s+(?:fails|failed|works|worked|succeeds|succeeded)\b", re.I),
    re.compile(r"\b(?:GTAO|the theory)\s+(?:is|was)\s+(?:confirmed|refuted|validated|falsified|vindicated|supported)\b", re.I),
    re.compile(r"\b(?:GTAO|the theory)\b[^.\n]{0,40}\b(?:nothing|no)\s+(?:\w+\s+)?(?:confirmed|refuted|validated|falsified)\b", re.I),
    re.compile(r"\bthe theory-specific structure (?:failed|fails|held|holds|works|worked)\b", re.I),
]
CONDITIONAL = re.compile(r"\b(?:if|whether|unless|would)\b", re.I)
REACH = re.compile(r"\b(?:the theory|GTAO)(?:'s)?\s+(?:reach|prospects|promise|value|future)\s+(?:is|are|grows|grew|extends|widens|"
                   r"narrows|shrinks|looks|improves|improved|now)\b"
                   r"|\bwhat (?:this|the|a) (?:test|result|miss|hit|run) (?:means|says) (?:for|about) (?:the theory|GTAO)\b", re.I)
GATE_OUTCOME = re.compile(r"\s+(?:PASS|STOP)\b")
QUOTED = re.compile(r"`[^`]*`|\"[^\"\n]*\"|“[^”\n]*”|'[^'\n]{3,}'")


def _sentences(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    for para in text.split("\n"):
        if para.lstrip().startswith(">") or para.lstrip().startswith("|"):
            continue  # quotes, and table rows (the row-by-row form)
        for s in re.split(r"(?<=[.!?])\s+", QUOTED.sub(" ", para)):
            if s.strip():
                yield s.strip()


def summary_fails(text, root=None, where="text", status=None):
    """Failure strings for summary sentences in text (a PR body or added Markdown lines).

    1. A whole-theory judgment ('the theory works', 'the theory is promising', ...) fails.
    2. A sentence on the theory's reach or prospects must name a ledger row with its exact status.
    3. A sentence that judges a ledger claim ("T61 holds", "T49 stays open") must quote that row's exact
       ledger status, or be a table row (the row-by-row form).
    status: {id: ledger status}; default is the ledger in root.
    """
    if status is None:
        rows, _r, _e = parse_ledger(read(root or repo_root(), "measurement/CLAIM_MAP_v2.md"))
        status = {r["id"]: r["status"] for r in rows}
    idrx = re.compile(r"(?<![A-Za-z0-9-])(" + "|".join(sorted(map(re.escape, status), key=len, reverse=True)) + r")(?![A-Za-z0-9-])")
    out = []
    for s in _sentences(text):
        if any(rx.search(s) for rx in WHOLE) and not CONDITIONAL.search(s):
            out.append("%s: whole-theory judgment; report row by row against named rivals: %s" % (where, s[:140]))
            continue
        # "GATE PASS" / "GATE STOP" are gate-read outcomes (process/PREREG_GATE.md), not the GATE ledger row
        found = [m for m in idrx.finditer(s) if not (m.group(1) == "GATE" and GATE_OUTCOME.match(s[m.end():]))]
        exact = {m.group(1) for m in found if re.search(r"(?<![\w-])(?:%s)(?![\w-])" % SURFACE.get(status[m.group(1)], "$^"), s, re.I)}
        # "T57's loophole stays open" judges the loophole, not T57
        judged = {m.group(1) for m in found if not re.match(r"['’]s\b", s[m.end():]) and JUDGE_NEAR.search(s[m.end():])}
        if REACH.search(s) and not exact:
            out.append("%s: judges the theory's reach without a ledger row and its exact status: %s" % (where, s[:140]))
        elif judged - exact and not CONDITIONAL.search(s):
            miss = sorted(judged - exact)
            out.append("%s: judges %s without its exact ledger status (%s): %s"
                       % (where, ", ".join(miss), "; ".join("%s is %s" % (i, status[i]) for i in miss), s[:140]))
    return out


def ledger_status(text):
    rows, _r, _e = parse_ledger(text)
    return {r["id"]: r["status"] for r in rows}


def check_summaries(root):
    """summary_fails on Markdown lines added since origin/main, outside reference/ (archived copies) and locked files."""
    import banned_words
    base = banned_words.base_ref(root)
    added = banned_words.added_lines(root, base) if base else None
    if not added:
        return []
    locked = banned_words.locked_paths(root)
    out = []
    for path, lines in sorted(added.items()):
        if path.startswith("records/reference/") or path in locked:
            continue
        for ln, line in lines:
            out += ["summary: " + x for x in summary_fails(line, root, "%s:%d" % (path, ln))]
    return out


# ---------------------------------------------------------------- LEDGER-1 (27 Nov 2026)
# Every folder that holds a scored results file (tools/facts.py scored_results, the definition the gate check also
# uses) has at least one row in measurement/CLAIM_MAP_v2.md whose cells name that folder or a file in it. Paths are
# compared through tools/movemap.py, so tests/X and records/tests/X are the same folder. A test name alone in prose is
# not enough, because names collide.
# Shrink-only: the folders that failed when the rule became a check (FAILURES LEDGER-1-GAP). Adding a row that names
# the folder removes it; tools/test_check_claims.py asserts this set equals the failing set, and nothing joins it.
LEDGER1_GRANDFATHERED = {
    "core/sim1_2026-11-21",
    "reviews/night2/SELF",
    "tests/C3",
    "tests/DECISIVE/banks",
    "tests/DECISIVE/glucose",
    "tests/DECISIVE/populations",
    "tests/DIR1",
    "tests/F1",
    "tests/KERNEL_MEASURE",
    "tests/LEARNSIM",
    "tests/LFK_SPF",
    "tests/ONSET_ACROSS_ALPHA",
    "theory/acting_derivation_checks",
    "theory/measured/grid_cross_2026-11-21",
}
LEDGER_PATH = re.compile(r"(?<![\w./-])((?:[A-Za-z0-9_.\-]+/)+[A-Za-z0-9_.\-]*)")


def ledger_paths(root):
    """Every path named in a table row of the claim map, in its pre-move form."""
    import movemap
    out = set()
    for line in read(root, "measurement/CLAIM_MAP_v2.md").splitlines():
        if line.startswith("|"):
            for p in LEDGER_PATH.findall(line):
                p = p.rstrip("/.")
                out.add(movemap.backward(p))
    return out


def scored_without_row(root):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import facts
    import movemap
    paths = ledger_paths(root)
    out = []
    for folder in facts.scored_folders(root):
        old = movemap.backward(folder)
        if not any(p == old or p.startswith(old + "/") for p in paths):
            out.append(old)
    return sorted(out)


def check_scored_has_row(root):
    return ["ledger-1: %s holds scored results and no claim-map row names it; add its path to the row's source cell" % f
            for f in scored_without_row(root) if f not in LEDGER1_GRANDFATHERED]


# ---------------------------------------------------------------- front-page cases (27 Nov 2026)
# Three levels: the core (the cost, the method, the hypothesis), the class designs the minimum gives (CORE.md section 4:
# layers, sharing, boundaries, rebuilding, acting, the swarm rule), and the cases in applications/README.md. README.md
# names core terms and designs and links the case index; it never names a case. The names come from that index's
# `cases` table, so the list has one home. Rows of the open-work tables (first cell a work ID) are work items, not
# front-page standing, and are not scanned.
CASES_BEGIN, CASES_END = "<!-- cases:begin -->", "<!-- cases:end -->"
# Shrink-only: README.md lines that named a case when the rule was adopted; tools/test_check_claims.py holds it equal
# to the failing set.
FRONT_CASES_PENDING = set()


def case_names(root):
    import movemap
    p = "applications/README.md"
    if not os.path.isfile(os.path.join(root, p)):
        p = movemap.forward(p)
    text = read(root, p) if os.path.isfile(os.path.join(root, p)) else ""
    if CASES_BEGIN not in text:
        return None
    names = []
    for line in text.split(CASES_BEGIN, 1)[1].split(CASES_END, 1)[0].splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 5 and c[0] != "case" and not set(c[4]) <= set("-: "):
            names += [n.strip() for n in c[4].split(";") if n.strip()]
    return names


def front_case_hits(root):
    names = case_names(root)
    if names is None:
        return ["front cases: applications/README.md has no cases table (%s)" % CASES_BEGIN]
    rx = re.compile(r"(?<![\w-])(" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)) + r")(?![\w-])", re.I)
    out = []
    for i, line in enumerate(read(root, "README.md").splitlines(), 1):
        if GAP_ID.match(line) and not line.startswith("| ID "):
            continue  # an open-work row
        for h in rx.findall(line):
            out.append("README.md:%d: names the case %r; name the design and link applications/README.md" % (i, h))
    return out


def check_front_cases(root):
    return ["front cases: " + x for x in front_case_hits(root) if x.split(": ")[0] not in FRONT_CASES_PENDING]


def lettered_rows(text):
    """{id: [(line number, section heading)]} for the lettered claim sections (above the headline ledger)."""
    out, sec = {}, ""
    pre = text.split(LEDGER_BEGIN, 1)[0] if LEDGER_BEGIN in text else text
    for i, line in enumerate(pre.splitlines(), 1):
        if line.startswith("## "):
            sec = line
        m = CLAIM_ROW.match(line)
        if m:
            out.setdefault(m.group(1), []).append((i, sec))
    return out


def _same_claim(root, ident, source, where):
    """True when a headline row's source is where the lettered row `ident` comes from: Appendix C of THEORY.md, the
    lettered row itself, a file its section heading names, or a table row of `ident` at the cited line."""
    line, sec = where
    path, _, rest = source.partition(":")
    num = re.match(r"\d+", rest)
    num = int(num.group(0)) if num else None
    if path == "THEORY.md":
        return True
    if path == "measurement/CLAIM_MAP_v2.md" and num == line:
        return True
    if "`%s`" % path in sec:
        return True
    full = os.path.join(root, path)
    if num and os.path.isfile(full):
        lines = read(root, path).splitlines()
        if num <= len(lines) and re.match(r"^\| %s \|" % re.escape(ident), lines[num - 1]):
            return True
    return False


def check_one_row_per_id(root, text, rows):
    """One id names one claim (R4). A lettered id is defined once; a headline row that reuses a lettered id must be
    that claim, not another file's result with the same label (the REP-R1 / SHANNON-S1 collision: a theory note's
    "Theorem R1" filed as R1 while R1 is a selection-axioms row). Process misses: one FAILURES row per id."""
    fails = []
    lett = lettered_rows(text)
    for ident, where in sorted(lett.items()):
        if len(where) > 1:
            fails.append("one row per id: %s is a lettered row %d times (lines %s)" % (ident, len(where), ", ".join(str(w[0]) for w in where)))
    for r in rows:
        ident = r.get("id", "")
        if ident in lett and len(lett[ident]) == 1 and not _same_claim(root, ident, r.get("source", ""), lett[ident][0]):
            line, sec = lett[ident][0]
            fails.append("one row per id: headline %s (source %s) reuses the id of a different claim, lettered row %s at "
                         "measurement/CLAIM_MAP_v2.md:%d (%s); give it a prefixed id such as NOTE-%s"
                         % (ident, r.get("source", ""), ident, line, sec.lstrip("# ")[:60], ident))
    fpath = os.path.join(root, "process", "FAILURES.md")
    if os.path.isfile(fpath):
        seen = {}
        for m in re.finditer(r"^\| [0-9-]{10} \| `([^`]+)`", read(root, "process/FAILURES.md"), re.M):
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
        fails += ["one row per id: FAILURES id %s has %d rows" % (k, v) for k, v in sorted(seen.items()) if v > 1]
    return fails


FRONT_BEGIN, FRONT_END = "<!-- front-results:begin -->", "<!-- front-results:end -->"
FRONT_SECTIONS = ("## What holds in general", "## What the minimum buys")
SCOPE_WORDS = re.compile(r"\b(GENERAL|WORKED-CLASS-ONLY|SYNTHESIS|CONJECTURE)\b")


def front_result_items(readme):
    """{heading: italic label} for the result items in README's two result sections."""
    items, on = {}, False
    for line in readme.splitlines():
        if line.startswith("## "):
            on = line.startswith(FRONT_SECTIONS)
            continue
        m = re.match(r"^(?:\d+\.|-) \*\*(.+?)\.?\*\*\s*\*([^*]+)\*", line) if on else None
        if m:
            items[m.group(1).rstrip(".")] = m.group(2)
    return items


def front_result_map(text):
    if FRONT_BEGIN not in text or FRONT_END not in text:
        return None
    out = {}
    for line in text.split(FRONT_BEGIN, 1)[1].split(FRONT_END, 1)[0].splitlines():
        cells = split_cells(line) if line.startswith("|") else []
        if len(cells) == 2 and cells[0] not in ("README item",) and not cells[0].startswith("-"):
            out[cells[0]] = [x.strip() for x in cells[1].split(",") if x.strip()]
    return out


def check_front_results(root, text, rows):
    """Front-page result lines are checked against ledger rows (R1, R7)."""
    fmap = front_result_map(text)
    if fmap is None:
        return ["front results: markers missing in measurement/CLAIM_MAP_v2.md"]
    items = front_result_items(read(root, "README.md")) if os.path.isfile(os.path.join(root, "README.md")) else {}
    byid = {r["id"]: r for r in rows}
    fails = []
    for h in sorted(set(items) - set(fmap)):
        fails.append("front results: README item %r has no row in the front-page table" % h)
    for h in sorted(set(fmap) - set(items)):
        fails.append("front results: table row %r names no README result item" % h)
    for h, ids in sorted(fmap.items()):
        scopes = set()
        for i in ids:
            r = byid.get(i)
            if r is None:
                fails.append("front results: %r cites %s, which is not a headline row" % (h, i))
                continue
            if "README" not in r.get("pages", ""):
                fails.append("front results: %r cites %s, whose pages do not list README" % (h, i))
            if SCOPE_WORDS.fullmatch(r.get("scope", "")):
                scopes.add(r["scope"])
        if h in items:
            said = set(SCOPE_WORDS.findall(items[h]))
            if said != scopes:
                fails.append("front results: README item %r is labelled %s; its rows have %s"
                             % (h, sorted(said) or "no scope", sorted(scopes) or "no scope"))
    return fails


# One definition of each scope word (SCOPE-DEF-1..3): only the ledger's scope header defines GENERAL,
# WORKED-CLASS-ONLY, SYNTHESIS and CONJECTURE. A maintained page may use the words and point to the header; a line
# that sets one up as a definition ("**WORD**: ...", "**WORD:** ...", "**WORD** means/is ...", "WORD: ..." at the
# start of a line or list item) fails unless the same sentence points to the scope header.
SCOPE_DEF = re.compile(r"(?:\*\*(GENERAL|WORKED-CLASS-ONLY|SYNTHESIS|CONJECTURE)(?:\*\*\s*(?::|means\b|is\b|=|—)|:\*\*)"
                       r"|^\s*(?:[-*]\s+|\d+\.\s+)?(GENERAL|WORKED-CLASS-ONLY|SYNTHESIS|CONJECTURE)\s*[:—])", re.M)
# A label list: another label is set up the same way on this line or the next or previous line. A single labelled
# claim ("- **CONJECTURE:** under a separation, ...") is a use of the word, not a definition.
LABEL_DEF = re.compile(r"\*\*([A-Z][A-Za-z()\- ]*[A-Z)])(?:\*\*\s*(?::|means\b|is\b|=|—)|:\*\*)")
SCOPE_HEADER_LINE = "The `scope` column"
SCOPE_DEF_SKIP = {"process/FAILURES.md"}  # the miss log quotes old definitions as evidence


def scope_def_hits(root, pages=None):
    if pages is None:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import check_consistency
        pages = check_consistency.MAINTAINED_DOCS
    out = []
    for p in pages:
        if p in SCOPE_DEF_SKIP or not os.path.isfile(os.path.join(root, p)):
            continue
        lines = read(root, p).splitlines()
        for n, line in enumerate(lines, 1):
            if p == "measurement/CLAIM_MAP_v2.md" and line.startswith(SCOPE_HEADER_LINE):
                continue
            near = [x for x in lines[max(0, n - 2):n + 1] if x.strip()]
            labels = {m.group(1) for x in near for m in LABEL_DEF.finditer(x)}
            for m in SCOPE_DEF.finditer(line):
                if len(labels - {m.group(1) or m.group(2)}) == 0:
                    continue
                rest = line[m.end():]
                sentence = re.split(r"(?<=[.;])\s|\*\*(?:[A-Z][A-Z-]+)", rest, maxsplit=1)[0]
                if "scope header" not in sentence:
                    out.append("%s:%d defines the scope word %s; only the scope header of measurement/CLAIM_MAP_v2.md "
                               "may define it (point there instead)" % (p, n, m.group(1) or m.group(2)))
    return out


# A bare id whose claim was renamed to a prefixed headline id (R1 -> REP-R1, S1 -> SHANNON-S1, F3 -> COAD-F3) is
# ambiguous on a front page or figure: the bare id is also a different lettered row. Name the headline id, or the
# note's own theorem ("Theorem R1").
TWIN_PAGES = ["README.md", "CORE.md"]


def ambiguous_ids(text, rows):
    twins = {}
    for r in rows:
        m = re.fullmatch(r"[A-Z]+-([A-Z]{1,3}\d+)", r.get("id", ""))
        if m:
            twins[m.group(1)] = r["id"]
    out = []
    for m in re.finditer(r"(?<![\w\-′'])([A-Z]{1,3}\d+)(?![\w\-′'])", text):
        bare = m.group(1)
        before = text[max(0, m.start() - 8):m.start()]
        if bare in twins and not before.endswith(("Theorem ", "Lemma ")):
            out.append((bare, twins[bare], text.count("\n", 0, m.start()) + 1))
    return out


def check_twins(root, rows):
    fails = []
    for p in TWIN_PAGES:
        if os.path.isfile(os.path.join(root, p)):
            for bare, twin, line in ambiguous_ids(read(root, p), rows):
                fails.append("ambiguous id: %s:%d names %s, which is also a different lettered row; write %s (or "
                             "'Theorem %s' for the note's own theorem)" % (p, line, bare, twin, bare))
    return fails


def check(root=None):
    """Return a list of failure strings (empty means pass)."""
    root = root or repo_root()
    cm_path = os.path.join(root, "measurement/CLAIM_MAP_v2.md")
    if not os.path.isfile(cm_path):
        return ["claims: measurement/CLAIM_MAP_v2.md missing"]
    text = read(root, "measurement/CLAIM_MAP_v2.md")
    rows, rules, errors = parse_ledger(text)
    if not rows:
        return errors
    errors.extend(check_sources(rows, root))
    errors.extend(check_edges(rows, claim_ids(text)))
    errors.extend(check_views(rows, root))
    errors.extend(check_rules(rules, rows, root))
    errors.extend(check_hypothesis(root))
    errors.extend(check_unmanaged(rows, root, claim_ids(text)))
    errors.extend(check_direction(root))
    errors.extend(check_work_rows(root))
    errors.extend(check_summaries(root))
    errors.extend(check_scored_has_row(root))
    errors.extend(check_front_cases(root))
    errors.extend(check_one_row_per_id(root, text, rows))
    errors.extend(check_front_results(root, text, rows))
    errors.extend("scope words: " + x for x in scope_def_hits(root))
    errors.extend(check_twins(root, rows))
    # de-duplicate, keep order
    out, seen = [], set()
    for e in errors:
        if e not in seen:
            seen.add(e)
            out.append(e)
    return out


def main(argv=None):
    argv = sys.argv if argv is None else argv
    if "--write" in argv:
        print("claims views are retired: front pages link to measurement/CLAIM_MAP_v2.md; nothing to write")
        return 2
    if "--summary" in argv:
        f = argv[argv.index("--summary") + 1]
        fails = summary_fails(open(f, encoding="utf-8").read(), None, f)
        for x in fails:
            print("  FAIL " + x)
        print("RESULT:", "FAIL" if fails else "PASS")
        return 1 if fails else 0
    root = argv[1] if len(argv) > 1 else repo_root()
    fails = check(root)
    if fails:
        for f in fails:
            print("  FAIL " + f)
        print("RESULT: FAIL")
        return 1
    print("claims: ledger, links, sources, edges, hypothesis, direction: OK")
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
