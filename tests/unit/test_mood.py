"""research/mood.py: the mood's history (K-mass-007): episodes, their runs, the yardsticks, the report."""
from tradelab.research import mood


def test_episode_needs_the_index_back_above_stay():
    # under 25 at 2, a bounce to 30 (not over 40) and under 25 again: one episode; back at 45, under 25: a second
    v = [50, 45, 20, 30, 22, 45, 10, 50]
    assert mood.episodes(v, 25, 40) == [2, 6]


def test_history_start_arms_nothing_until_above_rearm():
    assert mood.episodes([20, 15, 41, 24], 25, 40) == [3]


def test_plain_fear_leaves_out_extreme_starts():
    v = [50, 35, 45, 20, 45, 39]
    assert mood.episodes(v, 40, 40, below=25) == [1, 5]


def test_run_under_and_censoring():
    v = [20, 30, 35, 41, 10]
    assert mood.run_under(v, 0, 40) == (2, True)
    assert mood.run_under(v, 3, 40) == (1, False)        # the history ends under 40: a lower bound
    assert mood.time_above(v, 0, 40) == (3, True)
    assert mood.time_above(v, 4, 50) == (0, False)
    assert mood.time_above([60], 0, 50) == (0, True)


def test_share_skips_a_short_censored_run():
    v = [45, 20, 30, 30, 30, 30, 30, 45, 20, 30]      # one run of 5 ended, one of 1 still running
    s = mood.stats(v, mood.episodes(v, 25, 40), 40, 50, 5)
    assert (s["n"], s["censored"], s["hit"], s["counted"], s["share"]) == (2, 1, 1, 1, 1.0)


def test_bootstrap_is_seeded_and_one_sided():
    v = ([45] * 10 + [30] * 10) * 5
    lo = mood.bootstrap(v, 5, 1.0, 40, 5)
    assert lo == mood.bootstrap(v, 5, 1.0, 40, 5)
    assert 0 < lo < 0.2
    assert mood.bootstrap(v, 5, 0.0, 40, 5) == 1.0


def test_read_skips_blank_days(tmp_path):
    p = tmp_path / "s.csv"
    p.write_text("date,fear_greed,crypto\n2024-01-02,,30\n2024-01-01,20,25\n2024-01-03,x,\n", encoding="utf-8")
    assert mood.read(p) == [("2024-01-01", 20.0)]
    assert mood.read(p, "crypto") == [("2024-01-01", 25.0), ("2024-01-02", 30.0)]
    assert mood.read(tmp_path / "none.csv") == []


def test_report_says_too_few_and_lists_running_episode():
    v = [50, 45, 20, 30, 30, 30, 30, 30, 45, 55, 45, 20]
    rows = [(f"2024-01-{i + 1:02d}", float(x)) for i, x in enumerate(v)]
    out = mood.report(rows, "fear_greed")
    assert "Too few episodes to conclude** (2 of the 100" in out
    assert "| 2024-01-03 | 20 | 5 | 7 |" in out
    assert "| 2024-01-12 | 20 | 0+ (running) | 0+ (not yet) |" in out


def test_report_with_too_little_history():
    assert "Too little history" in mood.report([("2024-01-01", 20.0)])
