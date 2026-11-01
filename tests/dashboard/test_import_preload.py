"""The panel must not first-import tradelab modules inside request threads (_DeadlockError, 2026-11-01)."""
import subprocess
import sys


def test_dashboard_import_preloads_lazy_modules():
    code = ("import sys, tradelab.dashboard.app\n"
            "need = ['analyzer.stats', 'analyzer.flags', 'analyzer.load', 'research.gate', 'research.book',\n"
            "        'research.harvester', 'formations.run', 'formations.spec', 'formations.widen', 'broker.profiles', 'gitsync']\n"
            "missing = [m for m in need if 'tradelab.' + m not in sys.modules]\n"
            "assert not missing, missing\n")
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
