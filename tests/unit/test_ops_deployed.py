"""`ops ask deployed commit=<sha>` (T-109, src/tradelab/ops.py): does every Lab service and the Trader run that commit or
newer; the answer is held while a Lab service is still restarting on it. A local git repo, Docker faked."""
import json
import subprocess
from datetime import datetime, timezone

import pytest

from tradelab import ops

UTC = timezone.utc
NOW = datetime(2026, 10, 11, 12, 30, tzinfo=UTC)


def sh(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()


def commit(repo, rel, text, msg):
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    sh(repo, "add", rel)
    sh(repo, "commit", "-qm", msg)
    return sh(repo, "rev-parse", "HEAD")


@pytest.fixture
def lab(tmp_path, monkeypatch):
    for k, v in {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x"}.items():
        monkeypatch.setenv(k, v)
    bare, repo = tmp_path / "remote.git", tmp_path / "lab"
    sh(tmp_path, "init", "--bare", "-b", "main", str(bare))
    sh(tmp_path, "clone", "-q", str(bare), str(repo))
    sh(repo, "checkout", "-q", "-B", "main")
    c = {"code1": commit(repo, "src/a.py", "1", "code 1"), "code2": commit(repo, "src/a.py", "2", "code 2"),
         "docs": commit(repo, "docs/x.md", "d", "docs only")}
    sh(repo, "push", "-q", "origin", "main")
    (repo / "data" / "lab" / "code").mkdir(parents=True)
    return repo, c


def runs(repo, c, **svcs):
    for svc, rec in svcs.items():
        (repo / "data" / "lab" / "code" / f"{svc}.json").write_text(json.dumps(rec))


def docker(states=None, label=""):
    states = states or {"lab-sync": "running", "research": "running", "analyzer": "running", "lab-api": "running",
                        "trader": "running", "db": "running"}

    def run(cmd):
        if cmd[:3] == ["docker", "compose", "ps"]:
            return 0, "\n".join(json.dumps({"Service": s, "State": st}) for s, st in states.items())
        if cmd[:2] == ["docker", "inspect"]:
            return 0, label + "\n"
        return 1, ""
    return run


def everyone_on(repo, c, sha):
    runs(repo, c, **{s: {"commit": sha[:7], "since": "2026-10-11T12:00:00+00:00"} for s in ops.LAB_SERVICES})


def ask(repo, sha, run, waited=0):
    return ops.deployed(repo, repo / "data", {"kind": "deployed", "commit": sha[:7]}, run, waited, NOW)


def test_a_docs_commit_counts_as_deployed_where_the_code_is_the_same(lab):
    repo, c = lab
    everyone_on(repo, c, c["code2"])
    ok, text = ask(repo, c["docs"], docker(label=c["code2"][:12]))
    assert ok is True, text
    assert text.count(": deployed") == 5                                        # four Lab services and the Trader


def test_a_service_still_on_older_code_holds_the_answer_then_says_why(lab):
    repo, c = lab
    everyone_on(repo, c, c["code2"])
    runs(repo, c, research={"commit": c["code1"][:7], "since": "2026-10-11T11:00:00+00:00"})
    assert ask(repo, c["code2"], docker(label=c["code2"]))[0] is None             # held: it restarts within minutes
    ok, text = ask(repo, c["code2"], docker(label=c["code2"]), waited=ops.DEPLOY_WAIT_S + 1)
    assert ok is False and "research: BEHIND" in text and "restarts on new code" in text


def test_a_pinned_service_is_behind_at_once_and_says_rollback(lab):
    repo, c = lab
    everyone_on(repo, c, c["code2"])
    runs(repo, c, analyzer={"commit": c["code1"][:7], "since": "x", "pinned": True})
    ok, text = ask(repo, c["code2"], docker(label=c["code2"]))
    assert ok is False and "analyzer: BEHIND" in text and "ROLLBACK.md" in text


def test_the_trader_behind_names_its_next_autodeploy_but_holds_nothing(lab):
    repo, c = lab
    (repo / "scripts").mkdir()
    (repo / "scripts" / "trader_autodeploy.py").write_text("HOURS_UTC = (0, 17)\n")
    (repo / "data" / "trader_autodeploy.log").write_text("2026-10-11 09:07 UTC  wait (main x): busy: 1 position(s)\n")
    everyone_on(repo, c, c["code2"])
    ok, text = ask(repo, c["code2"], docker(label=c["code1"][:12]))
    assert ok is False and "trader: BEHIND" in text and "next at 17:07 UTC" in text and "busy" in text


def test_an_unknown_commit_waits_then_is_refused(lab):
    repo, c = lab
    assert ask(repo, "deadbee", docker())[0] is None
    ok, text = ask(repo, "deadbee", docker(), waited=ops.DEPLOY_WAIT_S + 1)
    assert ok is False and "unknown" in text


def test_deployed_takes_a_commit_hash_only(tmp_path):
    (tmp_path / "docker-compose.yml").write_text("services: {}\n")
    assert ops.validate({"kind": "deployed", "commit": "1a2b3c4"}, tmp_path) == ("deployed", [])
    for bad in ("main", "1a2; ls", "zz12345"):
        with pytest.raises(ops.OpsError):
            ops.validate({"kind": "deployed", "commit": bad}, tmp_path)
    assert ops.WHERE["deployed"] == "host"


def test_a_held_answer_is_looked_at_again_by_the_next_run(tmp_path, monkeypatch):
    (tmp_path / "control" / "ops").mkdir(parents=True)
    (tmp_path / "docker-compose.yml").write_text("services: {}\n")
    (tmp_path / "control" / "ops" / "d1.yaml").write_text("kind: deployed\ncommit: 1a2b3c4\n")
    answers, waited = [(None, ""), (True, "all deployed")], []

    def fake(root, data, spec, run, waited_s=0, now=None):
        waited.append(waited_s)
        return answers.pop(0)
    monkeypatch.setattr(ops, "deployed", fake)
    assert ops.run_pending(tmp_path, tmp_path / "data", "host", limit=5) == []
    assert not (tmp_path / "results" / "ops" / "d1.md").exists()
    assert ops.run_pending(tmp_path, tmp_path / "data", "host", limit=5) == ["d1"]
    text = (tmp_path / "results" / "ops" / "d1.md").read_text()
    assert "OK (ok)" in text and "all deployed" in text and waited[1] >= waited[0]
    assert ops.run_pending(tmp_path, tmp_path / "data", "host", limit=5) == []    # answered once
