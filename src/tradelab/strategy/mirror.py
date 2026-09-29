"""Mirror tests (the partner project's finding #11).

Mirroring prices around a reference (p -> 2*ref - p, high and low swapped) turns every up-move into the
same down-move. A strategy whose long and short sides are each other's mirror image must then make the
same decisions: longs on the original bars = shorts on the mirrored bars. A difference means one side
has a rule the other lacks, like the partner's asymmetric vote rule.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .series import BarSeries


def reference(s: BarSeries) -> float:
    """A round price near the data, so 2*ref - p stays positive and exact-ish."""
    m = float(np.nanmax(s.high)) if len(s) else 1.0
    return float(2 ** np.ceil(np.log2(max(m, 1e-9))))


def mirror_series(s: BarSeries, ref: float) -> BarSeries:
    r2 = 2.0 * ref
    return BarSeries(s.tf, s.time, r2 - s.open, r2 - s.low, r2 - s.high, r2 - s.close, s.volume, s.spread)


def mirror_data(data: dict[str, BarSeries], ref: float) -> dict[str, BarSeries]:
    return {tf: mirror_series(s, ref) for tf, s in data.items()}


@dataclass
class MirrorResult:
    compared: int = 0                       # decisions compared (both sides)
    signals: int = 0                        # of which signals
    mismatches: list = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.mismatches


def mirror_test(doc: dict, symbol: str, tf: str, data: dict[str, BarSeries], tolerance: float = 0.005) -> MirrorResult:
    """Compare long decisions on the bars with short decisions on the mirrored bars, and the other way round.

    Floating-point ties (a value exactly on a threshold) can flip in rare bars, so up to `tolerance` of
    the decisions may differ before the result counts as a mismatch. Signals are counted on their own as
    well (at most one tie, or `tolerance` of the signals), so a real asymmetry can't hide among many
    rejections (tools audit A-10)."""
    from .engine import Track
    ref = reference(data[tf])
    a, b = Track(doc, symbol, tf), Track(doc, symbol, tf)
    a.prepare(data)
    b.prepare(mirror_data(data, ref))
    da, db = a.scan(), b.scan()
    key = lambda d, flip: (d.i, ("short" if d.side == "long" else "long") if flip else d.side, d.outcome, d.code)  # noqa: E731
    sa, sb = {key(d, False) for d in da}, {key(d, True) for d in db}
    res = MirrorResult(compared=len(sa | sb))
    diff = sorted(sa ^ sb)
    signals = {k for k in sa | sb if k[2] == "signal"}
    sig_diff = [k for k in diff if k[2] == "signal"]
    res.signals = len(signals)
    if res.compared and len(diff) / res.compared > tolerance or len(sig_diff) > max(1, tolerance * len(signals)):
        res.mismatches = diff
    return res
