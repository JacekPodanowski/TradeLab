# TESTS · the nightly full test run

Written 2026-10-27 03:00 UTC · commit `36ee1b76` · ran 10 min · `pytest -q -n 2` on the Lab's checkout of main

**Status:** red (4 red)
**Counts:** 2190 passed, 4 failed, 0 errors, 23 skipped

## Red tests

| test | message | last commit on its file |
|---|---|---|
| `tests/unit/test_candidates.py::test_a_candidate_is_profitable_in_every_finished_period_with_enough_trades` |  | 2cbbdb10 Jacek Podanowski Nothing hangs: wider markets, a small-sample route to the demo, the 3-day rule (owner) |
| `tests/unit/test_candidates.py::test_it_gets_a_placebo_and_a_stress_job_once_and_they_parse` |  | 2cbbdb10 Jacek Podanowski Nothing hangs: wider markets, a small-sample route to the demo, the 3-day rule (owner) |
| `tests/unit/test_candidates.py::test_a_version_an_agent_already_tests_gets_no_second_job` |  | 2cbbdb10 Jacek Podanowski Nothing hangs: wider markets, a small-sample route to the demo, the 3-day rule (owner) |
| `tests/unit/test_luck.py::test_analyse_counts_every_try_and_judges_each_version` |  | 06bbd01a Claude developer: The Reality Check over a sweep's variants (2026-10-16 02:00) |
