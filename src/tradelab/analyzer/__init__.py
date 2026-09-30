"""L5 Analyzer (README Phase 2): the Lab's journal -> metrics -> results/ reports and the panel's tables.

    journal (Part 1's typed tables) ─► clean.py ─► metrics.py ─► flags.py ─► reports.py  results/*.md, data/*.csv
    backfill cells (Part 2)  ─────────────────────┘                     └──► panel.py    data/analyzer/*.json

    tradelab analyze [--brief]        one run now
    tradelab analyze worker           the `analyzer` service: BRIEF every 4 h, everything nightly (control/bot.yaml)

The spec is docs/REPORTS.md; the statistics rules are docs/EVOLUTION.md (stats.py).
"""
from .run import run

__all__ = ["run"]
