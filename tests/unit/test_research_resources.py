"""What the Lab may take from its machine: workers sized to LAB_CORES and LAB_RAM_MB, data/ against LAB_DISK_GB
(src/tradelab/research/resources.py; docs/VPS.md)."""
from datetime import datetime, timedelta, timezone

from tradelab.research import resources as R

UTC = timezone.utc
NOW = datetime(2026, 10, 10, 12, tzinfo=UTC)
NO_CGROUP = lambda: None                                             # noqa: E731


def _root(tmp_path, cores=6):
    (tmp_path / "control").mkdir(parents=True, exist_ok=True)
    (tmp_path / "control" / "bot.yaml").write_text(f"research:\n  cores: {cores}\n", encoding="utf-8")
    return tmp_path


def test_without_limits_the_cores_of_bot_yaml_decide(tmp_path):
    r = R.workers(_root(tmp_path), tmp_path / "data", env={}, now=NOW, cgroup=NO_CGROUP)
    assert (r["workers"], r["cores"], r["ram_mb"], r["mode"]) == (6, 6, None, "local")


def test_lab_cores_overrides_bot_yaml(tmp_path):
    r = R.workers(_root(tmp_path), tmp_path / "data", env={"LAB_CORES": "3", "LAB_MODE": "vps"}, now=NOW,
                  cgroup=NO_CGROUP)
    assert (r["workers"], r["mode"]) == (3, "vps")


def test_the_ram_limits_the_workers_before_the_cores_do(tmp_path):
    env = {"LAB_CORES": "3", "LAB_RAM_MB": "1700"}                 # (1700 - 400) // 600 = 2
    r = R.workers(_root(tmp_path), tmp_path / "data", env=env, now=NOW, cgroup=NO_CGROUP)
    assert r["workers"] == 2 and "fits 2 workers" in r["why"]
    assert R.workers(_root(tmp_path / "x"), tmp_path / "d", env={"LAB_RAM_MB": "100"}, now=NOW,
                     cgroup=NO_CGROUP)["workers"] == 1               # never none


def test_the_containers_memory_limit_counts_when_lab_ram_mb_is_unset(tmp_path):
    r = R.workers(_root(tmp_path), tmp_path / "data", env={"LAB_CORES": "4"}, now=NOW, cgroup=lambda: 1600)
    assert r["workers"] == 2


def test_cgroup_reads_a_limit_and_ignores_none(tmp_path):
    f = tmp_path / "memory.max"
    f.write_text("max\n")
    assert R.cgroup_ram_mb([str(f)]) is None
    f.write_text(str(2048 << 20))
    assert R.cgroup_ram_mb([str(tmp_path / "missing"), str(f)]) == 2048


def test_measured_peaks_size_the_workers_for_seven_days(tmp_path):
    data = tmp_path / "data"
    peaks = {1: 900, 2: 700}
    assert R.record_peaks(data, [1, 2], NOW, peak=peaks.get) == 900
    assert R.record_peaks(data, [2], NOW, peak=peaks.get) == 900   # today's highest stays
    assert R.worker_mb(data, NOW) == 1080                          # +20%
    env = {"LAB_CORES": "3", "LAB_RAM_MB": "2560"}
    assert R.workers(_root(tmp_path), data, env=env, now=NOW, cgroup=NO_CGROUP)["workers"] == 2
    later = NOW + timedelta(days=R.PEAK_DAYS)
    assert R.worker_mb(data, later) == R.WORKER_MB_MIN             # the old peak no longer counts
    R.record_peaks(data, [2], later, peak=peaks.get)
    assert list(R.read_peaks(data)) == [later.strftime("%Y-%m-%d")]  # older days dropped


def test_no_readable_process_records_nothing(tmp_path):
    assert R.record_peaks(tmp_path, [1], NOW, peak=lambda p: None) is None
    assert not R.peaks_path(tmp_path).exists()


def test_disk_is_over_only_with_a_limit(tmp_path):
    (tmp_path / "bars" / "X").mkdir(parents=True)
    (tmp_path / "bars" / "X" / "m.csv.gz").write_bytes(b"x" * 2048)
    assert R.dir_size_gb(tmp_path) == 2048 / (1 << 30)
    assert R.disk(tmp_path, env={}, size=lambda p: 50.0) == {"used_gb": 50.0, "limit_gb": None, "over": False}
    assert R.disk(tmp_path, env={"LAB_DISK_GB": "40"}, size=lambda p: 40.0)["over"]
    assert not R.disk(tmp_path, env={"LAB_DISK_GB": "40"}, size=lambda p: 39.9)["over"]
