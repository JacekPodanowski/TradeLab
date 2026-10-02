"""The evidence system (docs/EVIDENCE.md): how TradeLab decides what's real.

Three tiers, loose early and strict late: screen (is it worth more testing?), decide (do we act on it in
research? 90%), commit (do we bet on it?). Every decision is a named gate; its steps and numbers live in
control/evidence.yaml, bounded by the owner. Modules:
    config.py     control/evidence.yaml: gates, steps, parameters with the owner's bounds, tuned values
    gates.py      Sample, Verdict, Gate: `gate(name, root, data).test(sample, ...)`
    methods/      the toolbox (floor, ci, paired, bh, online_fdr, sequential, neighbours, oos, folds, halving,
                  drawdown, bootstrap_better, any, dsr, pbo)
    ledger.py     data/evidence/ledger.jsonl: every trial, decision and forward outcome
    stats.py      the statistics (clustered difference, BH, confidence sequences, LORD++, DSR, PBO)
    calibrate.py  tiers 1 and 2 tune themselves from forward outcomes, inside the owner's bounds
"""
from __future__ import annotations

from .config import Config, EvidenceError
from .gates import Gate, Sample, Verdict, config, gate
from .ledger import Ledger

EVIDENCE_V = 2          # the decision rules' version: a search measured under other rules is run again (like costs_v)
                        # 2: the evolver's minimum effect 0.15 → 0.10R (owner, 2026-10-02)

__all__ = ["EVIDENCE_V", "Config", "EvidenceError", "Gate", "Ledger", "Sample", "Verdict", "config", "gate"]
