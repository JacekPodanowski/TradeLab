"""A research task's real progress, in 10% steps (owner, 2026-10-06: smoother bars, ~10 small messages a task), and its save-and-stop point (owner, 2026-10-06; docs/CORES.md).

The work measures itself: a backtest by the months the engine has finished out of the period's (backtest/run.py),
a formation test by its tracks (formations/run.py), the bar check by its month files. It calls

    progress.part(done, total)             # an inner loop (a backtest's months)
    progress.part(done, total, outer=True) # the task's own loop: from then on, inner loops only check `stop`

and a scheduler worker (research/scheduler.py) hears about it only when the share crosses a 10% step: at most 10
messages a task, never per bar or per trade. Outside a worker (the CLI, the tests) nothing listens and a call costs
one comparison.

The same call is the task's stop point: when the worker's stop event is set (Sleep, meditation, new code), it
raises Cancelled, a BaseException, so no `except Exception` of the work swallows it. The work catches it where it
can save its place and raises it again with a `checkpoint` (a backtest: its engine state after the last month), so
the task resumes there next time and nothing done is lost. Inside `shielded()` the call never raises: a step that
must finish once begun (a formation test after its FDR trial is recorded) runs to its end.
"""
from __future__ import annotations

from contextlib import contextmanager

STEPS = 10                               # 10, 20, ... 100 %


class Cancelled(BaseException):
    """The scheduler stopped the task: it goes back to its lane's queue, resuming from `checkpoint` if one came."""

    def __init__(self, checkpoint: dict | None = None):
        super().__init__("cancelled")
        self.checkpoint = checkpoint


_sink = None                             # callable(share 0.2 .. 1.0) of the running task, or None
_stop = None                             # an Event: set = save and stop the running task
_outer = False                           # the task reports its own loop: inner loops stay quiet
_last = 0                                # the last step reported
_shield = 0                              # > 0: never stop here


def begin(sink, stop=None) -> None:
    global _sink, _stop, _outer, _last, _shield
    _sink, _stop, _outer, _last, _shield = sink, stop, False, 0, 0


def end() -> None:
    begin(None, None)


def stopping() -> bool:
    return _stop is not None and _stop.is_set() and not _shield


@contextmanager
def shielded():
    global _shield
    _shield += 1
    try:
        yield
    finally:
        _shield -= 1


def part(done: int, total: int, outer: bool = False) -> None:
    global _outer, _last
    if stopping():
        raise Cancelled()
    if _sink is None or total <= 0:
        return
    if outer:
        _outer = True
    elif _outer:
        return
    step = min(STEPS, int(done * STEPS // total))
    if step > _last:
        _last = step
        _sink(step / STEPS)
