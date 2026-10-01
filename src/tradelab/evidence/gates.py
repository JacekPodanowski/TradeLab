"""Gates: every "is this real?" decision has a name, and its steps and numbers live in control/evidence.yaml.

    from tradelab.evidence import Sample, gate
    v = gate("decide.evolver_finding", root, data).test(Sample.trades(mine, base=Sample.trades(parent)),
                                                        family="donchian_trend", subject="…", pool="evolver:…")
    v.result            "pass" | "fail" | "continue" (a sequential test that needs more data)
    v.why, v.num        the reason, and the numbers every step produced (p, q, d, lo, hi, n, …)

A gate runs its steps in order and stops at the first that fails; one that can't decide yet ("continue") lets
the rest run, and the gate continues unless a later step fails. Each step is a method (methods/) with the
gate's parameters for it.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from .config import Config, EvidenceError, load
from .ledger import Ledger


@dataclass
class Sample:
    """What a gate tests: values in time order (R per trade, or an event's excess), the cluster of each value
    (its UTC exit day), and optionally a base to compare with (the parent, the champion). A summary-only
    sample (n, e, sd without the values) serves where only a cell's summary exists."""
    values: list[float] | None = None
    days: list | None = None
    base: "Sample | None" = None
    n_: int | None = None
    e_: float | None = None
    sd_: float | None = None
    _cache: dict = field(default_factory=dict, repr=False)

    @classmethod
    def trades(cls, trades: list[tuple[str, float]], base: "Sample | None" = None) -> "Sample":
        """From [(exit ISO time, R)]: clustered by the exit's UTC day."""
        ts = sorted(trades)
        return cls([float(r) for _, r in ts], [t[:10] for t, _ in ts], base)

    @classmethod
    def summary(cls, n: int, e: float | None, sd: float | None) -> "Sample":
        """A cell's summary: every trade its own cluster (se = sd / sqrt(n))."""
        return cls(n_=int(n or 0), e_=e, sd_=sd)

    @classmethod
    def measured(cls, n: int, e: float | None, se: float | None, k: int, sd: float | None = None,
                 max_dd_r: float | None = None) -> "Sample":
        """Numbers already measured elsewhere (the analyzer's day-clustered summary)."""
        s = cls(n_=int(n or 0), e_=e, sd_=sd)
        s._cache["stats"] = {"n": int(n or 0), "e": e, "se": se, "k": int(k or 0), "sd": sd, "max_dd_r": max_dd_r}
        return s

    @property
    def n(self) -> int:
        return len(self.values) if self.values is not None else int(self.n_ or 0)

    def stats(self) -> dict:
        """{n, e, se, k (clusters), sd, max_dd_r}: day-clustered when days are known."""
        if "stats" not in self._cache:
            from ..analyzer.stats import max_drawdown
            from .stats import mean_se
            if self.values is not None:
                e, se, k = mean_se(self.values, self.days)
                n = len(self.values)
                sd = (sum((x - e) ** 2 for x in self.values) / (n - 1)) ** 0.5 if n > 1 else None
                dd = max_drawdown(self.values)
            else:
                n, e, sd, dd = self.n, self.e_, self.sd_, None
                se = sd / n ** 0.5 if sd is not None and n > 1 else None
                k = n
            self._cache["stats"] = {"n": n, "e": e, "se": se, "k": k, "sd": sd, "max_dd_r": dd}
        return self._cache["stats"]


@dataclass
class Verdict:
    gate: str
    tier: str
    result: str                                        # pass | fail | continue
    why: str
    num: dict = field(default_factory=dict)
    steps: list = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return self.result == "pass"

    def __bool__(self) -> bool:                        # `if gate(...).test(...):` reads as "passed"
        return self.passed


@dataclass
class Step:
    ok: bool | None                                    # True pass, False fail, None can't decide yet
    why: str
    num: dict = field(default_factory=dict)


class Ctx(dict):
    """What a method may read besides the sample: the gate, its tier, the family, the subject, the pool, the
    ledger, the numbers earlier steps produced (`num`), and anything the caller passed."""
    def __getattr__(self, k):
        try:
            return self[k]
        except KeyError as e:
            raise AttributeError(k) from e


def run_steps(steps: list[tuple[str, dict]], sample: Sample, ctx: Ctx) -> tuple[str, str, list[dict]]:
    """(result, why, [step records]) for a list of resolved steps; ctx.num collects every step's numbers."""
    from .methods import METHODS
    whys, recs, waiting = [], [], False
    for meth, params in steps:
        st = METHODS[meth](sample, params, ctx)
        ctx["num"].update(st.num)
        recs.append({"method": meth, "ok": st.ok, "why": st.why})
        if st.ok is False:
            return "fail", st.why, recs
        if st.ok is None:
            waiting = True
        whys.append(st.why)
    why = "; ".join(w for w in whys if w)
    return ("continue" if waiting else "pass"), why, recs


class Gate:
    def __init__(self, name: str, cfg: Config, ledger: Ledger | None):
        self.name, self.cfg, self.ledger = name, cfg, ledger
        spec = cfg.gate_spec(name)
        self.tier = spec["tier"]
        self.steps = cfg.resolved_steps(name)

    def param(self, method: str, key: str, default=None):
        for m, p in self.steps:
            if m == method and key in p:
                return p[key]
        return default

    def test(self, sample: Sample | None = None, *, family: str | None = None, subject: str | None = None,
             pool: str | None = None, record: bool = True, **ctx) -> Verdict:
        c = Ctx(gate=self.name, tier=self.tier, family=family, subject=subject, pool=pool, ledger=self.ledger,
                num={}, **ctx)
        result, why, recs = run_steps(self.steps, sample if sample is not None else Sample(), c)
        num = {k: v for k, v in c["num"].items() if isinstance(v, (int, float, str, bool, type(None)))}
        v = Verdict(self.name, self.tier, result, why, num, recs)
        if record and self.ledger is not None:
            self.ledger.decision({"gate": self.name, "tier": self.tier, "result": result, "why": why,
                                  "family": family, "subject": subject, "num": num})
        return v


_CACHE: dict = {}


def config(root: Path | None = None, data: Path | None = None) -> Config:
    """The loaded control/evidence.yaml (+ data's tuned values), reloaded when either file changes."""
    from .config import find
    paths = [find(root), Path(data) / "evidence" / "tuned.json" if data else None]
    stamp = tuple((str(p), p.stat().st_mtime_ns if p and p.exists() else 0) for p in paths)
    key = (str(root), str(data))
    hit = _CACHE.get(key)
    if hit and hit[0] == stamp:
        return hit[1]
    cfg = load(root, data)
    _CACHE[key] = (stamp, cfg)
    _GATES.clear()
    return cfg


_GATES: dict = {}


def gate(name: str, root: Path | None = None, data: Path | None = None) -> Gate:
    """The gate `name` from root's control/evidence.yaml, recording to data's ledger (none without data)."""
    cfg = config(root, data)
    key = (name, id(cfg), str(data))
    g = _GATES.get(key)
    if g is None:
        g = _GATES[key] = Gate(name, cfg, Ledger(data) if data is not None else None)
    return g


__all__ = ["Ctx", "EvidenceError", "Gate", "Sample", "Step", "Verdict", "config", "gate", "run_steps"]
