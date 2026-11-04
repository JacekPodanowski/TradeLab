# TESTS · the nightly full test run

Written 2026-11-04 03:00 UTC · commit `8ad15094` · ran 10 min · `pytest -q -n 2` on the Lab's checkout of main

**Status:** red (6 red)
**Counts:** 2403 passed, 6 failed, 0 errors, 29 skipped

## Red tests

| test | message | last commit on its file |
|---|---|---|
| `tests/unit/test_convert.py::test_the_harvester_runs_convert_jobs_before_any_topic` |  | 85912dca Claude executor: day plan read, bets 2-3 dead, harvester attempt log (2026-10-22 12:07) |
| `tests/unit/test_formationer.py::test_a_planted_pattern_is_confirmed` | ... | b106e7a6 Jacek Podanowski Run formation tests side by side on free cores |
| `tests/unit/test_formationer.py::test_a_formation_moving_against_its_claim_has_its_inverse_tested` |  | b106e7a6 Jacek Podanowski Run formation tests side by side on free cores |
| `tests/unit/test_formationer.py::test_an_edge_that_loses_on_a_1_atr_stop_gets_one_cost_aware_bracket` |  | b106e7a6 Jacek Podanowski Run formation tests side by side on free cores |
| `tests/unit/test_formationer.py::test_step_tests_one_formation_per_call` |  | b106e7a6 Jacek Podanowski Run formation tests side by side on free cores |
| `tests/unit/test_formationer.py::test_one_step_at_a_time_and_the_brief_line` |  | b106e7a6 Jacek Podanowski Run formation tests side by side on free cores |
