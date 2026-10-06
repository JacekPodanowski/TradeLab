# research/brief: what the free research agents may see

The Lab copies every file in this folder (except this README) into `WebHarvester/brief/`, with three more it
writes itself: `failed.md` (a copy of knowledge/failed.md), `costs.md` (from config/costs.yaml) and
`vocabulary.md` (the engine's indicators and functions). That folder is **the only part of TradeLab the agents
see** (`research/harvester.py` → `write_brief`; owner, 2026-10-06: the free models' providers may train on what
they read).

So nothing here may be private: no results of ours, no strategy or formation we trade or test, nothing from
the compendium or under_test.md, no account, money or e-mail. Generic examples only (archived, textbook ideas).

- `format.md`: the result file the agents write (their item kinds, the draft blocks the draft check
  validates).
- `formation_example.yaml`, `strategy_example.tsf.yaml`: one generic file of each, the shape to copy.

Edit these when the format changes; the next sync (every 30 s on the Lab) copies them.
