"""Reruns theory/sensor-price-2026-12-05/sensor_price_check.py and checks its key values (the slow continuum check is run by hand; see the note §7)."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.join(ROOT, "theory", "sensor-price-2026-12-05")


def test_sensor_price_check_passes():
    r = subprocess.run([sys.executable, os.path.join(HERE, "sensor_price_check.py")], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stdout + r.stderr
    for value in ("Psi_cont=1.714907135", "Psi_cont=4.390459424", "0.754765", "nu*(e=.2, D=.35) = 2.976074",
                  "heat=7.219107", "heat=7.998650", "Psi_cont(e*)=1.1880292", "RESULT: PASS"):
        assert value in r.stdout, value


def test_committed_outputs_carry_the_stated_values():
    with open(os.path.join(HERE, "continuum_program_check.out"), encoding="utf-8") as fh:
        out = fh.read()
    for value in ("corridor heat=1.7149071", "corridor heat=4.3904594", "corridor heat=1.1880292",
                  "corridor heat=4.5730857", "corridor heat=1.4231591", "value=1.4917172", "ratio=2.659644"):
        assert value in out, value
    assert out.count("agree=True") == 6
    with open(os.path.join(HERE, "phib.out"), encoding="utf-8") as fh:
        assert "nu=0.5 du=0.001: Phi^B=0.390399" in fh.read()
