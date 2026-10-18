"""The ops kinds auth_status and rebuild (src/tradelab/ops.py; T-111)."""
import json
from datetime import datetime, timedelta, timezone

import pytest

from tradelab import ops

NOW = datetime(2026, 10, 11, 18, 0, tzinfo=timezone.utc)
FAKE = {"OPENCODE_AUTH": "b64-OPENCODE-secret-zzz", "GIT_TOKEN": "github_pat_FAKE_secret_0123456789"}


@pytest.fixture
def lab(tmp_path, monkeypatch):
    monkeypatch.setattr(ops, "_git", lambda root, *a: "https://github.com/owner/repo.git" if a[0] == "remote" else "2026-10-11T09:00:00+00:00")
    root = tmp_path
    (root / "docker-compose.yml").write_text(
        "services:\n  research:\n  analyzer:\n  db:\n  trader:\n  harvester:\n  lab-sync:\n  lab-api:\n", encoding="utf-8")
    (root / ".env").write_text("".join(f"{k}={v}\n" for k, v in FAKE.items()), encoding="utf-8")
    data = root / "data"
    (data / "lab").mkdir(parents=True)
    (data / "research").mkdir(parents=True)
    (data / "brokers" / "ctrader").mkdir(parents=True)
    ok = (NOW - timedelta(minutes=1)).isoformat()
    (data / "lab" / "traders.json").write_text(json.dumps(
        {"active": "primary", "traders": {"primary": {"online": True, "last_ok": ok, "status": {"broker": {"connected": True}}}}}))
    (data / "brokers" / "ctrader" / "tokens.json").write_text(json.dumps(
        {"access_token": "ACCESS-fake-secret-111", "refresh_token": "REFRESH-fake-secret-222",
         "expires_at": (NOW + timedelta(days=20)).timestamp()}))
    (data / "research" / "harvester_status.json").write_text(json.dumps(
        {"topics": {"a": {"status": "done", "last": "2026-10-11T16:00:00Z"}}}))
    return root, data


def runner(logs="all quiet", tailscale=None):
    def run(cmd):
        if cmd[:3] == ["docker", "compose", "logs"]:
            return 0, logs
        if cmd[0] == "tailscale":
            if tailscale is None:
                raise FileNotFoundError("tailscale")
            return 0, json.dumps(tailscale)
        return 0, ""
    return run


TS_OK = {"BackendState": "Running", "Self": {"Online": True, "KeyExpiry": "2027-03-01T00:00:00Z"}}


def gh(status=200, push=True):
    return lambda url, token: (status, {"github-authentication-token-expiration": "2026-12-01 10:00:00 UTC"},
                               json.dumps({"permissions": {"push": push}}))


def test_auth_status_all_working_and_no_value_printed(lab):
    root, data = lab
    ok, out = ops.auth_status(root, data, runner(tailscale=TS_OK), fetch=gh(), now=NOW)
    assert ok and out.count("works") == 4
    for secret in (*FAKE.values(), "ACCESS-fake-secret-111", "REFRESH-fake-secret-222"):
        assert secret not in out
    for part in ("github_pat", "b64-OPEN", "ACCESS", "REFRESH"):          # no first characters either
        assert part not in out
    assert "2026-12-01" in out and "20 days" in out


def test_auth_status_names_what_does_not_work(lab):
    root, data = lab
    ok, out = ops.auth_status(root, data, runner(logs="2026-10-11T17:00:00.1Z harvester | 401 Unauthorized"),
                              fetch=gh(401), now=NOW)
    assert not ok
    assert out.count("NOT working") == 2 and "unknown" in out          # opencode, git; tailscale not installed here
    assert "github_pat" not in out and "Unauthorized" not in out


def test_auth_status_reports_an_expired_opencode_key(lab):
    root, data = lab
    logs = "2026-10-18 05:49:41,966 INFO harvester: explore-1 gave no result (This API key has expired. Create a new API key)"
    ok, out = ops.auth_status(root, data, runner(logs=logs), fetch=gh(), now=NOW)
    opencode = next(ln for ln in out.splitlines() if ln.startswith("- OpenCode"))
    assert not ok and "NOT working" in opencode and "say the login failed" in opencode
    assert "API key" not in out


def test_auth_status_trader_offline_or_unreadable(lab):
    root, data = lab
    (data / "lab" / "traders.json").write_text(json.dumps(
        {"active": "primary", "traders": {"primary": {"online": False, "last_ok": "2026-10-10T00:00:00+00:00"}}}))
    assert "NOT working" in ops.auth_status(root, data, runner(), fetch=gh(), now=NOW)[1].splitlines()[0]
    (data / "lab" / "traders.json").unlink()
    assert "unknown" in ops.auth_status(root, data, runner(), fetch=gh(), now=NOW)[1].splitlines()[0]


def test_auth_status_through_execute_hides_values(lab, monkeypatch):
    root, data = lab
    monkeypatch.setattr(ops, "_github_get", gh())
    res = ops.execute(root, "x", "kind: auth_status\n")
    assert res["kind"] == "auth_status"
    body = ops.write_result(root, "x", "abc", res, NOW).read_text(encoding="utf-8")
    assert not any(v in body for v in FAKE.values())


@pytest.mark.parametrize("service,why", [("trader", "ask the owner"), ("db", "ask the owner"), ("dashboard", "must be one of")])
def test_rebuild_refuses_trader_db_and_unknown(lab, service, why):
    root, _ = lab
    res = ops.execute(root, "r", f"kind: rebuild\nservice: {service}\n")
    assert res["status"] == "refused" and why in res["output"]


def image_runner(created, calls):
    cfg = json.dumps({"services": {"research": {"image": "tradelab:latest"}}})

    def run(cmd):
        calls.append(cmd)
        if cmd[:3] == ["docker", "compose", "config"]:
            return 0, cfg
        if cmd[:3] == ["docker", "image", "inspect"]:
            return 0, created + "\n"
        if cmd[:4] == ["docker", "compose", "up", "-d"]:
            return 0, "\n".join(f"step {i}" for i in range(100))
        if cmd[:3] == ["docker", "compose", "ps"]:
            return 0, "research  running"
        return 0, ""
    return run


def test_rebuild_nothing_to_rebuild_then_builds_once_an_hour(lab, monkeypatch):
    root, data = lab
    spec = {"kind": "rebuild", "service": "research"}
    calls = []
    monkeypatch.setattr(ops, "_git", lambda root, *a: "2026-10-11T10:00:00+00:00")            # inputs older than the image
    ok, status, out = ops.rebuild(root, data, spec, image_runner("2026-10-11T12:00:00.123456789Z", calls), now=NOW.timestamp())
    assert (ok, status) == (False, "refused") and "nothing to rebuild" in out
    assert not any(c[:4] == ["docker", "compose", "up", "-d"] for c in calls)

    calls.clear()
    monkeypatch.setattr(ops, "_git", lambda root, *a: "2026-10-11T14:00:00+00:00")            # pyproject changed after the image
    ok, status, out = ops.rebuild(root, data, spec, image_runner("2026-10-11T12:00:00Z", calls), now=NOW.timestamp())
    assert ok and "step 99" in out and "step 69" not in out and "research  running" in out
    assert ["docker", "compose", "up", "-d", "--build", "research"] in calls

    ok, status, out = ops.rebuild(root, data, spec, image_runner("2026-10-11T12:00:00Z", []), now=NOW.timestamp() + 600)
    assert (ok, status) == (False, "refused") and "once an hour" in out
    ok, status, _ = ops.rebuild(root, data, spec, image_runner("2026-10-11T12:00:00Z", []), now=NOW.timestamp() + 3700)
    assert ok


def test_rebuild_unreadable_image_is_refused(lab):
    root, data = lab
    ok, status, out = ops.rebuild(root, data, {"service": "research"}, lambda cmd: (1, ""), now=NOW.timestamp())
    assert (ok, status) == (False, "refused") and "can't tell" in out


def test_new_kinds_are_host_kinds_and_validate():
    assert ops.WHERE["auth_status"] == ops.WHERE["rebuild"] == "host"
    with pytest.raises(ops.OpsError):
        ops.validate({"kind": "auth_status", "service": "x"}, ".")
