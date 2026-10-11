"""results/ERRORS.md: finding, grouping and masking the errors of a compose log (src/tradelab/errorlog.py; T-110)."""
from datetime import datetime, timezone

from tradelab import errorlog as el

TRACE = [
    "Traceback (most recent call last):",
    '  File "/app/src/tradelab/research/worker.py", line 120, in run',
    "    task()",
    "ValueError: bad cell 17 for id 3f2a9c1b77",
]


def log(svc, rows):
    return "\n".join(f"{svc}-1  | {ts} {msg}" for ts, msg in rows)


def test_traceback_found_once_and_grouped_across_numbers():
    rows = []
    for k, ts in enumerate(["2026-10-11T10:00:01.1Z", "2026-10-11T12:30:00.5Z"]):
        rows += [(ts, "tick")] + [(ts, t.replace("17", str(17 + k)).replace("3f2a9c1b77", f"aa{k}bb99ccdd")) for t in TRACE]
    groups = el.group(el.find_errors(log("research", rows)))
    assert len(groups) == 1
    g = groups[0]
    assert g["service"] == "research" and g["count"] == 2
    assert g["first"].startswith("2026-10-11T10") and g["last"].startswith("2026-10-11T12")
    assert g["example"].splitlines()[-1].startswith("ValueError: bad cell")


def test_logged_error_with_traceback_is_one_error():
    rows = [("2026-10-11T10:00:00Z", "2026-10-11 10:00:00 ERROR sync failed")] + [("2026-10-11T10:00:00Z", t) for t in TRACE]
    found = el.find_errors(log("lab-sync", rows))
    assert len(found) == 1 and found[0]["head"].endswith("sync failed") and found[0]["lines"][-1].startswith("ValueError")


def test_single_error_lines_and_quiet_lines():
    text = log("analyzer", [("2026-10-11T10:00:00Z", "all good, errors: 0"), ("2026-10-11T10:01:00Z", "ERROR db down after 3 tries"),
                             ("2026-10-11T10:02:00Z", "ERROR db down after 9 tries")])
    groups = el.group(el.find_errors(text))
    assert len(groups) == 1 and groups[0]["count"] == 2 and groups[0]["service"] == "analyzer"


def test_example_keeps_only_the_last_lines():
    long = ["Traceback (most recent call last):"] + [f"  File \"f{i}.py\", line {i}" for i in range(40)] + ["KeyError: 'x'"]
    g = el.group(el.find_errors(log("research", [("2026-10-11T10:00:00Z", m) for m in long])))[0]
    assert len(g["example"].splitlines()) == el.EXAMPLE_LINES and g["example"].endswith("KeyError: 'x'")


def test_newest_first_and_capped():
    rows = [(f"2026-10-11T{h:02d}:00:00Z", f"ERROR kind{chr(97 + h)} broke") for h in range(el.MAX_GROUPS + 3)]
    groups = el.group(el.find_errors(log("research", rows)))
    assert groups[0]["last"] > groups[1]["last"]
    out = el.render(groups, datetime(2026, 10, 11, 23, tzinfo=timezone.utc))
    assert out.count("\n## ") == el.MAX_GROUPS and "3 older group(s) not shown" in out


def test_clean_log_says_none():
    out = el.render([], datetime(2026, 10, 11, 23, tzinfo=timezone.utc))
    assert "none in 24h" in out


def test_secrets_never_reach_the_file(tmp_path):
    (tmp_path / ".env").write_text("TRADER_PW=hunter2hunter2\nSHORT=ab\nLAB_MODE=vps\n", encoding="utf-8")
    (tmp_path / ".env.vps").write_text("LINK=10.9.8.7-secretvalue\n", encoding="utf-8")
    token = "ghp_" + "A1b2C3d4" * 4
    text = log("lab-sync", [("2026-10-11T10:00:00Z", f"ERROR login failed password=hunter2hunter2 token: {token} host 10.9.8.7-secretvalue"),
                            ("2026-10-11T10:00:01Z", "ERROR key abcdefghij0123456789ABCDEFGHIJ0123456789xx used")])
    calls = []

    def run(cmd):
        calls.append(cmd)
        return 0, text

    assert el.write(tmp_path, run=run, force=True)
    body = (tmp_path / "results" / "ERRORS.md").read_text(encoding="utf-8")
    for secret in ("hunter2hunter2", token, "secretvalue", "abcdefghij0123456789"):
        assert secret not in body
    assert "<hidden>" in body and calls[0][:3] == ["docker", "compose", "logs"]


def test_fresh_file_is_not_rewritten_and_docker_failure_keeps_it(tmp_path):
    assert el.write(tmp_path, run=lambda c: (0, ""), force=True)
    assert not el.write(tmp_path, run=lambda c: (0, "x"))         # younger than REFRESH_MIN
    before = (tmp_path / "results" / "ERRORS.md").read_text(encoding="utf-8")
    assert not el.write(tmp_path, run=lambda c: (1, ""), force=True)
    assert (tmp_path / "results" / "ERRORS.md").read_text(encoding="utf-8") == before
