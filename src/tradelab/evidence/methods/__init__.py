"""The methods a gate's steps may use (docs/EVIDENCE.md §4). Each one is a function registered by name:

    @method("name")
    def name(sample: Sample, p: dict, ctx: Ctx) -> Step: ...

`p` holds the step's parameters from control/evidence.yaml (tuned and defaulted), `ctx` the gate, the family,
the pool, the ledger, `num` (earlier steps' numbers) and what the caller passed. Adding a method = one function
here (or a new module imported at the bottom) + its tests + a step in a gate's YAML.
"""
from __future__ import annotations

from typing import Callable

METHODS: dict[str, Callable] = {}


def method(name: str):
    def reg(fn):
        METHODS[name] = fn
        return fn
    return reg


from . import basic, book, climb, fdr, holdout, sequential  # noqa: E402,F401  (registers the built-in methods)
