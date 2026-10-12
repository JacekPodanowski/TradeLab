# research/brief: what the free research agents may see

The Lab writes `WebHarvester/brief/` from this folder, as three files (owner, 2026-10-09: fewer files to read;
T-67): `how.md` (format.md, the engine's vocabulary and the two examples below), `known.md` (what to skip: their
own failed drafts with the numbers, knowledge/failed.md's lines, our strategy and formation names, leads seen or
dropped, the sources and blocked sites earlier results used) and `costs.md` (from config/costs.yaml). That folder
is **the only part of TradeLab the agents see** (`research/harvester.py` → `write_brief`; owner, 2026-10-06: the
free models' providers may train on what they read).

So nothing here may be private: no results of ours (beyond failed.md and the numbers of their own failed
drafts), no rules of a strategy or formation we trade or test (names only), nothing from the compendium, worked.md or
under_test.md, no account, money or e-mail. Generic examples only (archived, textbook ideas).

- `format.md`: how the agents work for us: the draft files (TradeLab imports and tests them by itself, T-64),
  the check tool, the result file and its item kinds.
- `formation_example.yaml`, `strategy_example.tsf.yaml`: one generic file of each, the shape to copy.

Edit these when the format changes; the next sync (every 30 s on the Lab) writes the brief again.
