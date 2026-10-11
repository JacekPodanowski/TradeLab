"""What the Lab may take from its machine: LAB_CORES workers, LAB_RAM_MB shared per task (research/memory.py),
data/ against LAB_DISK_GB (src/tradelab/research/resources.py; docs/VPS.md)."""
from tradelab.research import resources as R

NO_CGROUP = lambda: None                                             # noqa: E731


def _root(tmp_path, cores=6):
    (tmp_path / "control").mkdir(parents=True, exist_ok=True)
    (tmp_path / "control" / "bot.yaml").write_text(f"research:\n  cores: {cores}\n", encoding="utf-8")
    return tmp_path


def test_without_limits_the_cores_of_bot_yaml_decide(tmp_path):
    r = R.workers(_root(tmp_path), tmp_path / "data", env={}, cgroup=NO_CGROUP)
    assert (r["workers"], r["cores"], r["ram_mb"], r["mode"]) == (6, 6, None, "local")


def test_lab_cores_overrides_bot_yaml(tmp_path):
    r = R.workers(_root(tmp_path), tmp_path / "data", env={"LAB_CORES": "3", "LAB_MODE": "vps"},
                  cgroup=NO_CGROUP)
    assert (r["workers"], r["mode"]) == (3, "vps")


def test_the_ram_never_cuts_the_cores_it_is_shared_per_task(tmp_path):
    env = {"LAB_CORES": "4", "LAB_RAM_MB": "1700"}                 # T-116: 4 cores stay, the tasks share 1700 MB
    r = R.workers(_root(tmp_path), tmp_path / "data", env=env, cgroup=NO_CGROUP)
    assert (r["workers"], r["ram_mb"]) == (4, 1700) and "share 1700 MB" in r["why"]


def test_the_containers_memory_limit_counts_when_lab_ram_mb_is_unset(tmp_path):
    r = R.workers(_root(tmp_path), tmp_path / "data", env={"LAB_CORES": "4"}, cgroup=lambda: 1600)
    assert (r["workers"], r["ram_mb"]) == (4, 1600)


def test_cgroup_reads_a_limit_and_ignores_none(tmp_path):
    f = tmp_path / "memory.max"
    f.write_text("max\n")
    assert R.cgroup_ram_mb([str(f)]) is None
    f.write_text(str(2048 << 20))
    assert R.cgroup_ram_mb([str(tmp_path / "missing"), str(f)]) == 2048


def test_disk_is_over_only_with_a_limit(tmp_path):
    (tmp_path / "bars" / "X").mkdir(parents=True)
    (tmp_path / "bars" / "X" / "m.csv.gz").write_bytes(b"x" * 2048)
    assert R.dir_size_gb(tmp_path) == 2048 / (1 << 30)
    assert R.disk(tmp_path, env={}, size=lambda p: 50.0) == {"used_gb": 50.0, "limit_gb": None, "over": False}
    assert R.disk(tmp_path, env={"LAB_DISK_GB": "40"}, size=lambda p: 40.0)["over"]
    assert not R.disk(tmp_path, env={"LAB_DISK_GB": "40"}, size=lambda p: 39.9)["over"]
