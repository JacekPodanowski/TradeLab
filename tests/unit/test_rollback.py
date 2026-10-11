"""A way back from bad code (T-109, src/tradelab/rollback.py): a Lab service crash-looping on new code pins the
known-good code, writes results/ROLLBACK.md, and main's next code change is tried again. A local git repo, Docker
faked, the clock given."""
import json
import subprocess
from datetime import datetime, timezone

import pytest

from tradelab import ops, rollback as rb

UTC = timezone.utc
T0 = datetime(2026, 10, 11, 12, tzinfo=UTC).timestamp()
MIN = 60


def sh(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def code(repo, text):
    (repo / "src").mkdir(exist_ok=True)
    (repo / "src" / "a.py").write_text(text)
    sh(repo, "add", "src")
    sh(repo, "commit", "-qm", text)
    return sh(repo, "rev-parse", "HEAD")


class Docker:
    def __init__(self):
        self.calls = []

    def __call__(self, cmd):
        self.calls.append(cmd)
        if cmd[:4] == ["docker", "compose", "ps", "--services"]:
            return 0, "lab-sync\nresearch\nanalyzer\nlab-api\ntrader\n"
        if cmd[:3] == ["docker", "compose", "logs"]:
            return 0, "Traceback (most recent call last):\nImportError: boom\nGIT_TOKEN=ghp_secret\n"
        return 0, ""

    def recreated(self):
        return [c for c in self.calls if "--force-recreate" in c]


@pytest.fixture
def lab(tmp_path, monkeypatch):
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x"}.items():
        monkeypatch.setenv(k, v)
    sh(tmp_path, "init", "-q", "-b", "main")
    (tmp_path / "data" / "lab" / "code").mkdir(parents=True)
    return tmp_path


def services(restarts=0, research="running", exit_code=0, health=""):
    out = {s: {"state": "running", "exit_code": 0, "restarts": 0, "health": ""} for s in rb.LAB}
    out["research"] = {"state": research, "exit_code": exit_code, "restarts": restarts, "health": ""}
    out["lab-api"]["health"] = health
    out["trader"] = {"state": "running", "exit_code": 0, "restarts": 9, "health": ""}
    return out


def record(repo, sha, pinned=False):
    for s in rb.LAB:
        (repo / "data" / "lab" / "code" / f"{s}.json").write_text(json.dumps({"commit": sha[:7], **({"pinned": True} if pinned else {})}))


def tick(repo, docker, minutes, svcs):
    return rb.Rollback(repo, docker, ops.redact, now=T0 + minutes * MIN).tick(svcs)


def state(repo):
    return json.loads((repo / "data" / "lab" / "rollback.json").read_text())


def test_a_code_every_service_ran_15_minutes_becomes_the_known_good(lab):
    good = code(lab, "v1")
    record(lab, good)
    d = Docker()
    assert tick(lab, d, 0, services())[0] == "none"
    assert tick(lab, d, 10, services())[0] == "none"                             # not long enough yet
    assert tick(lab, d, 16, services())[0] == "good" and state(lab)["known_good"] == good


def test_a_crash_loop_on_new_code_pins_the_known_good_and_reports_it(lab):
    good = code(lab, "v1")
    record(lab, good)
    d = Docker()
    for m in (0, 16):
        tick(lab, d, m, services())
    bad = code(lab, "v2 broken")
    assert tick(lab, d, 20, services(restarts=1))[0] == "none"
    assert tick(lab, d, 25, services(restarts=2))[0] == "none"                   # 1 restart on this code so far
    action, why = tick(lab, d, 30, services(restarts=5))
    assert action == "rollback" and "research" in why
    assert (lab / "data" / "lab" / "pin" / "active").read_text() == good
    assert (lab / "data" / "lab" / "pin" / good / "src" / "a.py").read_text() == "v1"
    assert d.recreated() and d.recreated()[0][-4:] == ["lab-sync", "research", "analyzer", "lab-api"]   # never the Trader
    report = (lab / "results" / "ROLLBACK.md").read_text()
    assert bad[:7] in report and good[:7] in report and "ImportError: boom" in report and "ghp_secret" not in report
    st = state(lab)
    assert st["active"] and st["bad"] == bad
    assert sh(lab, "rev-parse", "HEAD") == bad                                   # git history untouched


def test_main_moving_past_the_bad_code_is_tried_again(lab):
    good = code(lab, "v1")
    record(lab, good)
    d = Docker()
    for m, n in ((0, 0), (16, 0)):
        tick(lab, d, m, services(n))
    code(lab, "v2 broken")
    for m, n in ((20, 0), (25, 4)):
        tick(lab, d, m, services(n))
    assert state(lab)["active"]
    assert tick(lab, d, 30, services(4))[0] == "none"                            # pinned until main changes
    code(lab, "v3 fixed")
    assert tick(lab, d, 35, services(4))[0] == "retry"
    assert not (lab / "data" / "lab" / "pin" / "active").exists() and not state(lab)["active"]
    assert "Tried again" in (lab / "results" / "ROLLBACK.md").read_text()


def test_crashing_on_the_known_good_too_is_not_the_code(lab):
    good = code(lab, "v1")
    record(lab, good)
    d = Docker()
    for m in (0, 16):
        tick(lab, d, m, services())
    bad = code(lab, "v2")
    for m, n in ((20, 0), (25, 4)):
        tick(lab, d, m, services(n))
    record(lab, good, pinned=True)
    tick(lab, d, 30, services(4))
    assert tick(lab, d, 35, services(8))[0] == "not_code"
    assert state(lab)["cleared"] == bad and not (lab / "data" / "lab" / "pin" / "active").exists()
    for m, n in ((40, 8), (45, 12)):                                             # the same code crashes on: left alone
        assert tick(lab, d, m, services(n))[0] == "none"


def test_nothing_happens_without_a_known_good_or_on_one_code_reload(lab):
    code(lab, "v1")
    d = Docker()
    for m, n in ((0, 0), (5, 3), (10, 6)):
        action, why = tick(lab, d, m, services(n))
    assert action == "none" and "no known-good" in why and not d.recreated()
    good = code(lab, "v2")
    record(lab, good)
    for m in (20, 36):
        tick(lab, d, m, services(6))
    code(lab, "v3")                                                              # each worker restarts once on new code
    for m, n in ((40, 6), (45, 7), (50, 7)):
        assert tick(lab, d, m, services(n))[0] == "none"


def test_a_failing_healthcheck_twice_in_a_row_rolls_back(lab):
    good = code(lab, "v1")
    record(lab, good)
    d = Docker()
    for m in (0, 16):
        tick(lab, d, m, services())
    code(lab, "v2")
    assert tick(lab, d, 20, services(health="unhealthy"))[0] == "none"
    action, why = tick(lab, d, 25, services(health="unhealthy"))
    assert action == "rollback" and "lab-api: its healthcheck failed" in why
