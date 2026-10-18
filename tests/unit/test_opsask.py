"""`tradelab ops ask | show | clean` (src/tradelab/opsask.py): a cloud-like run (git only, no ssh, no Docker) asks the
VPS Lab, waits for its answer on `main`, and cleans up. The "VPS" here is a second clone that runs ops.run_pending
and pushes its answer, as the Lab does."""
import subprocess

import pytest

from tradelab import ops, opsask

COMPOSE = "name: tradelab\nservices:\n  db:\n    image: x\n  research:\n    image: y\n"


def g(root, *args):
    p = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", str(root), *args],
                       capture_output=True, text=True)
    assert p.returncode == 0, (args, p.stderr)
    return p.stdout


@pytest.fixture
def world(tmp_path, monkeypatch):
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    seed = tmp_path / "seed"
    subprocess.run(["git", "clone", "-q", str(origin), str(seed)], check=True, capture_output=True)
    (seed / "docker-compose.yml").write_text(COMPOSE)
    g(seed, "checkout", "-q", "-b", "main")
    g(seed, "add", ".")
    g(seed, "commit", "-q", "-m", "seed")
    g(seed, "push", "-q", "origin", "main")
    cloud, vps = tmp_path / "cloud", tmp_path / "vps"
    for d in (cloud, vps):
        subprocess.run(["git", "clone", "-q", str(origin), str(d)], check=True, capture_output=True)
        for k, v in (("user.name", "t"), ("user.email", "t@t")):
            g(d, "config", k, v)
    (vps / "data").mkdir()
    monkeypatch.setattr(ops.subprocess, "run", _docker_fake(ops.subprocess.run))
    return cloud, vps


def _docker_fake(real):
    """Docker answers with a fixed table; git and everything else run for real."""
    def run(cmd, **kw):
        if cmd[0] == "docker":
            return subprocess.CompletedProcess(cmd, 0, "NAME CPU MEM\nresearch 3% 400MiB\n", "")
        return real(cmd, **kw)
    return run


def lab_answers(vps):
    """The VPS Lab: pull, run what waits (both runners), publish results/ops/."""
    g(vps, "pull", "-q", "--rebase", "origin", "main")
    done = ops.run_pending(vps, vps / "data", "host", limit=10) + ops.run_pending(vps, vps / "data", "container", limit=10)
    if done:
        g(vps, "add", "results/ops")
        g(vps, "commit", "-q", "-m", "lab: ops answers")
        g(vps, "push", "-q", "origin", "HEAD:main")
    return done


def test_a_cloud_run_asks_and_gets_the_vps_answer(world):
    cloud, vps = world
    out, t = [], [0.0]

    def sleep(s):                                          # while the cloud waits, the VPS answers
        t[0] += s
        lab_answers(vps)
    code = opsask.ask(cloud, "stats", [], wait=True, poll_s=60, sleep=sleep, clock=lambda: t[0], out=out.append,
                      oid="stats-1")
    assert code == 0, out
    assert "asked control/ops/stats-1.yaml" in out[0] and "research 3% 400MiB" in out[-1] and out[-1].splitlines()[1].startswith("OK")
    code = opsask.ask(cloud, "logs", ["service=research", "lines=20"], wait=True, sleep=sleep, clock=lambda: t[0],
                      out=out.append, oid="logs-1")
    assert code == 0 and "# ops logs-1: logs service=research lines=20" in out[-1]
    assert opsask.show(cloud, "logs-1", out=out.append) == 0
    g(cloud, "pull", "-q", "--rebase", "origin", "main")
    assert opsask.clean(cloud, out=out.append) == 0
    g(vps, "pull", "-q", "--rebase", "origin", "main")
    assert not list((vps / "control" / "ops").glob("*.yaml")) and not list((vps / "results" / "ops").glob("*.md"))


def test_a_refused_request_is_never_pushed(world):
    cloud, _ = world
    out = []
    assert opsask.ask(cloud, "restart", ["service=dashboard"], out=out.append) == 2
    assert out[0].startswith("refused: service must be one of") and "ops" not in g(cloud, "log", "--format=%s")


def test_no_answer_in_time_says_how_to_look_later(world):
    cloud, _ = world
    out, t = [], [0.0]
    code = opsask.ask(cloud, "compose_ps", [], wait=True, wait_max_s=120, poll_s=60,
                      sleep=lambda s: t.__setitem__(0, t[0] + s), clock=lambda: t[0], out=out.append, oid="ps-1")
    assert code == 3 and "tradelab ops show ps-1" in out[-1]


def test_an_answer_to_an_older_content_is_not_taken(world):
    cloud, vps = world
    out = []
    opsask.ask(cloud, "stats", [], out=out.append, oid="st")
    lab_answers(vps)
    g(cloud, "pull", "-q", "--rebase", "origin", "main")
    (cloud / "control" / "ops" / "st.yaml").write_text("kind: stats\nnote: again\n")    # asked again, new content
    g(cloud, "commit", "-q", "-am", "again")
    g(cloud, "push", "-q", "origin", "HEAD:main")
    assert opsask.show(cloud, "st", out=out.append) == 3


def test_the_request_text_round_trips(tmp_path):
    spec = opsask.spec_of("research_sleep", ["for=2h", "reason=disk: almost full"], note="from the Executor")
    assert ops.parse(opsask.text_of(spec)) == spec
    with pytest.raises(opsask.AskError):
        opsask.spec_of("logs", ["research"])
