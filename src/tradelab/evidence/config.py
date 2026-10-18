"""control/evidence.yaml: the gates, their steps and every number (docs/EVIDENCE.md §3).

A parameter is a plain value, or `{value, min, max, auto, step}`:
    value   what the gate uses; the Executor may set it inside [min, max]
    min/max the owner's bounds: a value (or a tuned value) outside them is refused with a reason
    auto    the calibrator (calibrate.py) may move it, one `step` at a time, inside the bounds
A step without `conf` takes its tier's default (`defaults.<tier>.conf`). The commit tier never tunes itself: an
`auto: true` there is refused. Tuned values live in data/evidence/tuned.json (written by the calibrator only).

Without a control/evidence.yaml under `root` (a test's temporary repo), the repo's own file is used.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import yaml

TIERS = ("screen", "decide", "commit")


class EvidenceError(ValueError):
    """A bad control/evidence.yaml, an unknown gate or method, or a value outside the owner's bounds."""


def _repo_file() -> Path:
    return Path(__file__).resolve().parents[3] / "control" / "evidence.yaml"


def is_spec(x) -> bool:
    return isinstance(x, dict) and "value" in x


@dataclass
class Param:
    key: str                         # "decide.evolver_finding.bh.q" or "defaults.decide.conf"
    value: object
    min: float | None = None
    max: float | None = None
    auto: bool = False
    step: float | None = None
    tuned: bool = False              # the value came from data/evidence/tuned.json

    def check(self, v) -> None:
        if self.min is not None and v < self.min or self.max is not None and v > self.max:
            raise EvidenceError(f"{self.key}: {v} is outside the owner's bounds [{self.min}, {self.max}]")


@dataclass
class Config:
    gates: dict
    defaults: dict
    calibrate: dict
    tuned: dict = field(default_factory=dict)
    source: str = ""

    # ---------------- parameters ----------------
    def param(self, key: str, spec, tier: str | None = None) -> Param:
        if not is_spec(spec):
            return Param(key, spec)
        p = Param(key, spec["value"], spec.get("min"), spec.get("max"), bool(spec.get("auto")), spec.get("step"))
        if p.auto and tier == "commit":
            raise EvidenceError(f"{key}: the commit tier never tunes itself (auto: true is refused)")
        p.check(p.value)
        t = self.tuned.get(key)
        if p.auto and t is not None:
            try:
                p.check(t["value"])
                p.value, p.tuned = t["value"], True
            except (EvidenceError, KeyError, TypeError):
                pass                                # the owner narrowed the bounds since: the file's value holds
        return p

    def params(self) -> list[Param]:
        """Every tunable-or-bounded parameter, for the calibrator and the reports."""
        out = []
        for tier, d in self.defaults.items():
            for k, spec in (d or {}).items():
                if is_spec(spec):
                    out.append(self.param(f"defaults.{tier}.{k}", spec, tier))
        for name, g in self.gates.items():
            for i, st in enumerate(g.get("steps") or []):
                for k, spec in st.items():
                    if is_spec(spec):
                        out.append(self.param(f"{name}.{step_id(g, i)}.{k}", spec, g.get("tier")))
        return out

    def tier_default(self, tier: str, key: str):
        spec = (self.defaults.get(tier) or {}).get(key)
        return None if spec is None else self.param(f"defaults.{tier}.{key}", spec, tier).value

    def gate_spec(self, name: str) -> dict:
        g = self.gates.get(name)
        if g is None:
            raise EvidenceError(f"unknown gate {name!r} (control/evidence.yaml → gates)")
        return g

    def resolved_steps(self, name: str) -> list[tuple[str, dict]]:
        """[(method, {param: value})] for a gate, with tuned values and tier defaults applied."""
        g = self.gate_spec(name)
        tier = g.get("tier")
        out = []
        for i, st in enumerate(g.get("steps") or []):
            out.append(self._resolve(name, tier, g, i, st))
        return out

    def _resolve(self, name, tier, g, i, st) -> tuple[str, dict]:
        meth = st.get("method")
        vals = {}
        for k, spec in st.items():
            if k == "method":
                continue
            if k == "steps":                         # `any`: sub-steps, resolved the same way
                vals[k] = [self._resolve(f"{name}.{step_id(g, i)}", tier, {"steps": spec}, j, sub)
                           for j, sub in enumerate(spec)]
                continue
            vals[k] = self.param(f"{name}.{step_id(g, i)}.{k}", spec, tier).value
        if "conf" not in vals and tier and self.tier_default(tier, "conf") is not None:
            vals["conf"] = self.tier_default(tier, "conf")
        return meth, vals


def step_id(g: dict, i: int) -> str:
    """A step's name in a parameter key: its method, or method#i when the gate uses that method twice."""
    steps = g.get("steps") or []
    m = steps[i].get("method")
    return m if sum(1 for s in steps if s.get("method") == m) == 1 else f"{m}#{i}"


def find(root: Path | None = None) -> Path:
    """root's control/evidence.yaml, else the repo's (TRADELAB_ROOT / the working directory, then the package's)."""
    from ..paths import repo_root
    for base in (root, repo_root()):
        if base is not None and (Path(base) / "control" / "evidence.yaml").exists():
            return Path(base) / "control" / "evidence.yaml"
    return _repo_file()


def load(root: Path | None = None, data: Path | None = None) -> Config:
    p = find(root)
    try:
        doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError) as e:
        raise EvidenceError(f"{p}: {e}") from e
    tuned = {}
    if data is not None:
        try:
            tuned = json.loads((Path(data) / "evidence" / "tuned.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            tuned = {}
    cfg = Config(doc.get("gates") or {}, doc.get("defaults") or {}, doc.get("calibrate") or {}, tuned, str(p))
    validate(cfg)
    return cfg


def validate(cfg: Config) -> None:
    """Refuse a bad file with a reason: unknown tier or method, a step without a method, a value out of bounds."""
    from .methods import METHODS
    for tier in cfg.defaults:
        if tier not in TIERS:
            raise EvidenceError(f"defaults.{tier}: unknown tier (one of {', '.join(TIERS)})")

    def check_steps(name, tier, steps):
        if not isinstance(steps, list) or not steps:
            raise EvidenceError(f"{name}: a gate needs a list of steps")
        for st in steps:
            if not isinstance(st, dict) or st.get("method") not in METHODS:
                raise EvidenceError(f"{name}: unknown method {st.get('method') if isinstance(st, dict) else st!r} "
                                    f"(known: {', '.join(sorted(METHODS))})")
            if st["method"] == "any":
                check_steps(f"{name}.any", tier, st.get("steps"))

    for name, g in cfg.gates.items():
        if (g or {}).get("tier") not in TIERS:
            raise EvidenceError(f"{name}: tier must be one of {', '.join(TIERS)}")
        check_steps(name, g["tier"], g.get("steps"))
        cfg.resolved_steps(name)                       # bounds and the commit tier's no-auto rule
    cfg.params()
