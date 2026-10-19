# TESTS · the nightly full test run

Written 2026-10-19 03:00 UTC · commit `c7c458da` · ran 7 min · `pytest -q -n 2` on the Lab's checkout of main

**Status:** red (2 red)
**Counts:** 2492 passed, 2 failed, 0 errors, 36 skipped

## Red tests

| test | message | last commit on its file |
|---|---|---|
| `tests/dashboard/test_research_trader_pages.py::test_the_webharvester_page_shows_the_agent_the_topics_and_recent_work` |  | 10bfdf9c Jacek Podanowski Panel: Sleep and zzz act on the PC helper only; Pause VPS research apart; one work line (T-102) |
| `tests/unit/test_vps_pull.py::test_the_pc_command_prints_what_the_vps_did` |  | 5d08c5e8 Jacek Podanowski tradelab vps pull: the VPS pulls main at once when asked, through the lab-api |
