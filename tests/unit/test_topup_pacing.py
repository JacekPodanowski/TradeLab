"""Top-up pacing and 503 backoff (research/topup.PacedSource), fake clock and sleep."""
import pytest

from tradelab.research.topup import PacedSource
from tradelab.sync.client import TraderError


class Src:
    name = "b"

    def __init__(self, errors):
        self.errors, self.calls = list(errors), 0

    def fetch(self, *a):
        self.calls += 1
        if self.errors:
            raise self.errors.pop(0)
        return ["bar"]


def make(src, **kw):
    t = {"now": 0.0}
    sleeps = []

    def sleep(s):
        sleeps.append(s)
        t["now"] += s
    return PacedSource(src, pace=0.75, sleep=sleep, rand=lambda: 1.0, clock=lambda: t["now"], **kw), sleeps


def test_paces_consecutive_calls():
    p, sleeps = make(Src([]))
    p.fetch("X", "M1", 0, 1)
    p.fetch("X", "M1", 1, 2)
    assert sleeps == [pytest.approx(0.75)]


def test_backoff_exponential_capped_then_succeeds():
    p, sleeps = make(Src([TraderError(503, "rate")] * 3), retries=4)
    assert p.fetch("X", "M1", 0, 1) == ["bar"]
    backoffs = [s for s in sleeps if s > 1]
    assert backoffs == [2.0, 4.0, 8.0]


def test_bounded_retries_then_raises():
    src = Src([TraderError(503, "rate")] * 10)
    p, sleeps = make(src, retries=2)
    with pytest.raises(TraderError):
        p.fetch("X", "M1", 0, 1)
    assert src.calls == 3


def test_other_errors_not_retried():
    src = Src([TraderError(500, "boom")])
    p, _ = make(src)
    with pytest.raises(TraderError):
        p.fetch("X", "M1", 0, 1)
    assert src.calls == 1
