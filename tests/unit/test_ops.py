"""control/ops/*.yaml: allowlisted checks on the VPS Lab, answered in results/ops/ (src/tradelab/ops.py)."""
import subprocess
import sys

import pytest

from tradelab import ops


@pytest.fixture
def repo(tmp_path):
    (tmp_path / "control" / "ops").mkdir(parents=True)
    (tmp_path / "tests" / "unit").mkdir(parents=True)
    (tmp_path / "tests" / "unit" / "test_a.py").write_text("def test_a():\n    pass\n")
    (tmp_path / "data").mkdir()
    (tmp_path / "docker-compose.yml").write_text(
        "name: tradelab\nservices:\n  db:\n    image: x\n  research:   # the cores\n    image: y\n  lab-api:\n    image: z\nvolumes:\n  pg:\n")
    return tmp_path


def put(repo, oid, text):
    (repo / "control" / "ops" / f"{oid}.yaml").write_text(text)


class Fake:
    """subprocess.run stand-in: records the argument lists and answers with `out`."""
    def __init__(self, out="ok\n", code=0):
        self.calls, self.out, self.code = [], out, code

    def __call__(self, cmd, **kw):
        self.calls.append(cmd)
        return subprocess.CompletedProcess(cmd, self.code, self.out, "")


@pytest.fixture
def fake(monkeypatch):
    f = Fake()
    monkeypatch.setattr(ops.subprocess, "run", f)
    return f


def test_parse_is_flat_key_value_only():
    assert ops.parse("# c\nkind: logs\nservice: research\nlines: '50'\n") == {"kind": "logs", "service": "research", "lines": "50"}
    for bad in ("kind logs", "kind: a\nkind: b", "Kind: x", "- kind: x"):
        with pytest.raises(ops.OpsError):
            ops.parse(bad)


def test_pytest_command_is_a_fixed_argument_list(repo):
    kind, cmd = ops.validate({"kind": "pytest", "path": "tests/unit/test_a.py::test_a"}, repo)
    assert kind == "pytest" and cmd[-1] == "tests/unit/test_a.py::test_a" and cmd[:3] == [sys.executable, "-m", "pytest"]


@pytest.mark.parametrize("spec,why", [
    ({"kind": "pytest", "path": "tests/unit/test_a.py; rm -rf /"}, "path must be"),
    ({"kind": "pytest", "path": "tests/../src/x.py"}, "path must be"),
    ({"kind": "pytest", "path": "src/tradelab/ops.py"}, "path must be"),
    ({"kind": "pytest", "path": "tests/unit/missing.py"}, "does not exist"),
    ({"kind": "pytest"}, "takes path"),
    ({"kind": "shell", "cmd": "ls"}, "kind must be"),
    ({"kind": "du", "path": "/"}, "takes no arguments"),
    ({"kind": "logs", "service": "research; id", "lines": "5"}, "service must be"),
    ({"kind": "logs", "service": "research", "lines": "501"}, "lines must be"),
    ({"kind": "logs", "service": "research", "lines": "-1"}, "lines must be"),
    ({"kind": "compose_ps", "extra": "x"}, "unknown key"),
])
def test_refused(repo, spec, why):
    with pytest.raises(ops.OpsError, match=why):
        ops.validate(spec, repo)


def test_logs_service_comes_from_the_compose_file(repo):
    assert ops.compose_services(repo) == ["db", "research", "lab-api"]
    kind, cmd = ops.validate({"kind": "logs", "service": "lab-api", "lines": "20"}, repo)
    assert cmd == ["docker", "compose", "logs", "--no-color", "--tail", "20", "lab-api"]


def test_runs_once_per_content_and_publishes_the_answer(repo, fake):
    put(repo, "t1", "kind: research_status\nnote: after the deploy\n")
    assert ops.run_pending(repo, repo / "data", "container") == ["t1"]
    md = (repo / "results" / "ops" / "t1.md").read_text()
    assert md.startswith("# ops t1: research_status") and "OK (exit 0)" in md and "note: after the deploy" in md
    assert fake.calls[0][-2:] == ["research", "status"]
    assert ops.run_pending(repo, repo / "data", "container") == []          # same content: not again
    put(repo, "t1", "kind: research_status\nnote: again\n")
    assert ops.run_pending(repo, repo / "data", "container") == ["t1"]      # edited: runs again


def test_each_runner_takes_only_its_own_kinds(repo, fake):
    put(repo, "a", "kind: compose_ps\n")
    put(repo, "b", "kind: trader_status\n")
    assert ops.run_pending(repo, repo / "data", "container", limit=5) == ["b"]
    assert ops.run_pending(repo, repo / "data", "host", limit=5) == ["a"]
    assert fake.calls[-1] == ["docker", "compose", "ps", "-a"]


def test_a_bad_file_gets_a_refusal_not_silence(repo, fake):
    put(repo, "bad", "kind: pytest\npath: tests/unit/test_a.py && curl x\n")
    put(repo, "worse", "this is not an ops file\n")
    assert sorted(ops.run_pending(repo, repo / "data", "container", limit=5)) == ["bad", "worse"]
    assert not fake.calls
    assert "refused" in (repo / "results" / "ops" / "bad.md").read_text()
    assert "expected `key: value`" in (repo / "results" / "ops" / "worse.md").read_text()


def test_pytest_waits_while_research_sleeps(repo, fake):
    put(repo, "p", "kind: pytest\npath: tests/unit/test_a.py\n")
    put(repo, "s", "kind: du\n")
    assert ops.run_pending(repo, repo / "data", "container", asleep=True, limit=5) == ["s"]
    assert ops.run_pending(repo, repo / "data", "container", limit=5) == ["p"]


def test_failure_and_timeout_are_reported(repo, monkeypatch):
    put(repo, "f", "kind: trader_status\n")
    monkeypatch.setattr(ops.subprocess, "run", Fake("boom\n", 2))
    ops.run_pending(repo, repo / "data", "container")
    assert "FAILED (exit 2)" in (repo / "results" / "ops" / "f.md").read_text()

    def slow(cmd, **kw):
        raise subprocess.TimeoutExpired(cmd, 1)
    put(repo, "g", "kind: du\n")
    monkeypatch.setattr(ops.subprocess, "run", slow)
    ops.run_pending(repo, repo / "data", "container")
    assert "timed out" in (repo / "results" / "ops" / "g.md").read_text()


def test_answer_is_cut_to_its_tail_and_secrets_are_hidden(repo, monkeypatch):
    out = "\n".join(f"line {i}" for i in range(1000)) + "\nLAB_TOKEN=abc123secret\nauthorization: Bearer xyz\n"
    monkeypatch.setattr(ops.subprocess, "run", Fake(out))
    put(repo, "big", "kind: du\n")
    ops.run_pending(repo, repo / "data", "container")
    md = (repo / "results" / "ops" / "big.md").read_text()
    assert "(the last lines)" in md and "line 999" in md and "line 10\n" not in md
    assert "abc123secret" not in md and "xyz" not in md and "LAB_TOKEN=<hidden>" in md


def test_only_the_vps_runs_ops():
    assert ops.enabled({"LAB_MODE": "vps"}) and not ops.enabled({"LAB_MODE": "local"}) and not ops.enabled({})


# ---------------- HEALTH: the Lab's disk, workers and containers ----------------
def test_health_lab_lines_show_disk_workers_and_restarts():
    from tradelab.analyzer.jobs import lab_lines
    lab = {"resources": {"disk": {"used_gb": 12.5, "limit_gb": 70, "over": False}, "workers": 3, "cores": 4,
                         "ram_mb": 5632, "mode": "vps", "why": "4 cores; the tasks share 5632 MB"},
           "in_use": 2,
           "containers": {"at": "2026-10-11T10:00:00+00:00",
                          "services": {"research": {"state": "running", "restarts": 2}, "harvester": {"state": "exited", "restarts": 0}}}}
    text = "\n".join(lab_lines(lab))
    assert "disk: data/ 12.5 GB of 70 GB" in text and "workers: 3 of 4 cores" in text and "in use now 2" in text
    assert "not running: harvester exited" in text and "restarts since created: research 2" in text


def test_health_lab_lines_say_when_nothing_is_known_yet():
    from tradelab.analyzer.jobs import lab_lines
    text = "\n".join(lab_lines(None))
    assert "disk: not measured yet" in text and "containers: no snapshot" in text


def test_watchdog_snapshot_has_state_and_restarts():
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("lab_watchdog", Path(__file__).resolve().parents[2] / "scripts" / "lab_watchdog.py")
    w = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    rows = [{"Service": "research", "ID": "abcdef0123456789", "State": "running", "Status": "Up 2 hours", "ExitCode": 0}]
    assert w.snapshot(rows, {"abcdef012345": 3}) == {"research": {"state": "running", "status": "Up 2 hours", "exit_code": 0, "restarts": 3, "health": ""}}


def test_the_research_worker_answers_container_ops_on_the_vps(repo, fake, monkeypatch):
    from types import SimpleNamespace

    from tradelab.research.worker import ResearchWorker
    put(repo, "w1", "kind: trader_status\n")
    stub = SimpleNamespace(root=repo, data=repo / "data", ops_thread=None)
    stub._run_ops = lambda asleep: ops.run_pending(repo, repo / "data", "container", asleep=asleep)
    monkeypatch.setenv("LAB_MODE", "local")
    ResearchWorker._ops(stub, True)
    assert stub.ops_thread is None and not (repo / "results").exists()          # the PC's Lab never writes results
    monkeypatch.setenv("LAB_MODE", "vps")
    ResearchWorker._ops(stub, True)
    stub.ops_thread.join(5)
    assert (repo / "results" / "ops" / "w1.md").exists()


def test_broker_symbols_lists_the_names_the_trader_offers(repo, monkeypatch):
    from tradelab.sync import client
    monkeypatch.setattr(client.TraderClient, "symbols", lambda self: ["XAUUSD", "EURUSD"])
    env = {"TRADER_URL": "http://t:1", "TRADER_TOKEN": "s3cret-token"}
    ok, out = ops.broker_symbols(repo, repo / "data", env)
    assert ok and out.splitlines() == ["2 symbols offered by the broker", "EURUSD", "XAUUSD"]
    assert "s3cret-token" not in out


def test_broker_symbols_reports_a_refused_login_and_a_missing_token(repo, monkeypatch):
    from tradelab.sync import client
    def refuse(self):
        raise client.TraderError(401, "bad token")
    monkeypatch.setattr(client.TraderClient, "symbols", refuse)
    ok, out = ops.broker_symbols(repo, repo / "data", {"TRADER_URL": "http://t:1", "TRADER_TOKEN": "x"})
    assert not ok and "bad token" in out
    ok, out = ops.broker_symbols(repo, repo / "data", {"TRADER_URL": "http://t:1"})
    assert not ok and "TRADER_TOKEN" in out


def test_broker_symbols_is_a_container_kind_without_arguments(repo):
    put(repo, "s1", "kind: broker_symbols\n")
    assert ops.kind_of("kind: broker_symbols\n") == "broker_symbols"
    assert ops.WHERE["broker_symbols"] == "container"


def test_spreads_switch_posts_the_switch_and_reports_the_state(repo, monkeypatch):
    from tradelab.sync import client
    sent = []
    def fake(self, method, path, body=None):
        sent.append((method, path, body))
        return {"on": True, "changed": True} if method == "POST" else {"on": True, "symbols": 3}
    monkeypatch.setattr(client.TraderClient, "_json", fake)
    ok, out = ops.spreads_switch(repo, repo / "data", True, {"TRADER_URL": "http://t:1", "TRADER_TOKEN": "s3cret-token"})
    assert ok and out.startswith("quotes on the Trader: ON (changed)") and "s3cret-token" not in out
    assert sent[0] == ("POST", "/quotes", {"on": True})


def test_spreads_switch_says_when_the_trader_has_no_quotes_yet(repo, monkeypatch):
    from tradelab.sync import client
    def refuse(self, *a, **k):
        raise client.TraderError(404, "not found")
    monkeypatch.setattr(client.TraderClient, "_json", refuse)
    ok, out = ops.spreads_switch(repo, repo / "data", True, {"TRADER_URL": "http://t:1", "TRADER_TOKEN": "x"})
    assert not ok and "/quotes" in out


def test_spreads_kinds_are_container_kinds_without_arguments(repo):
    for k in ("spreads_on", "spreads_off"):
        put(repo, k, f"kind: {k}\n")
        assert ops.kind_of(f"kind: {k}\n") == k and ops.WHERE[k] == "container"
