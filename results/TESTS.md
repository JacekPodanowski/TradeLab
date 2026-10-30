# TESTS · the nightly full test run

Written 2026-10-30 03:00 UTC · commit `bc87dcbd` · ran 10 min · `pytest -q -n 2` on the Lab's checkout of main

**Status:** red (26 red)
**Counts:** 2342 passed, 26 failed, 0 errors, 29 skipped

## Red tests

| test | message | last commit on its file |
|---|---|---|
| `tests/unit/test_strategy_files.py::test_identity_and_required_sections[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_identity_and_required_sections[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_identity_and_required_sections[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_scope_and_description[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_scope_and_description[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_scope_and_description[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_timeframes[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_timeframes[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_timeframes[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_params_and_tuning[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_params_and_tuning[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_params_and_tuning[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_durations_and_holding[aroon_crossover/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_durations_and_holding[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_durations_and_holding[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_durations_and_holding[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_times_fall_on_bar_closes[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_times_fall_on_bar_closes[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_times_fall_on_bar_closes[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_expressions_use_known_functions[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_expressions_use_known_functions[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_expressions_use_known_functions[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_symbols_mapped_and_overrides_valid[h_td_sequential_setup/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_symbols_mapped_and_overrides_valid[schaff_tc_cycle/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_symbols_mapped_and_overrides_valid[vortex_pure_cross/v1.tsf.yaml]` |  | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
| `tests/unit/test_strategy_files.py::test_magic_numbers_unique` | FileNot... | 47250a8a Claude developer: Measure the demo's swaps against the cost model (2026-10-25 14:00) |
