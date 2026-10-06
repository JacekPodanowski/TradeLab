"""The research lanes' shared CPU budget (owner, 2026-10-06): up to `research.cores` (control/bot.yaml, 5 of the
Lab's 8) for all research together, so the PC stays usable.

Each lane (research/lanes.py: strategy backtests, formations, the evolver, knowledge tests) is its own process
and owns one core while it runs a step: never more than `total` in use, so a lane waits to start its step while
the spare cores are lent out (a batch: minutes at most). The cores no lane is using are spare: a step that can run backtests side
by side (evolver/pool.run: a backfill batch, a research job's runs, a formation's tracks, the evolver's units)
takes as many spare cores as it asks for and finds free, for one batch, and gives them back after it. So every
lane moves forward at once, and a lane alone gets the whole budget.

    budget = CoreBudget(5, ["backtests", "formations", "evolver", "knowledge"])
    budget.start("formations") ... budget.take("formations", 3) -> 0..3 extra ... budget.give_back(...) ... budget.stop(...)

Outside the lanes (a shell's `tradelab research job`, the tests) nothing is limited: `extra(k)` returns k.
"""
from __future__ import annotations

import multiprocessing as mp
import time


class CoreBudget:
    """Shared between processes (multiprocessing Value/Array/Lock): pass it to each lane process at its start."""

    def __init__(self, total: int, lanes: list[str], ctx=None):
        ctx = ctx or mp.get_context()
        self.lanes = list(lanes)
        self.total = ctx.Value("i", int(total), lock=False)
        self.busy = ctx.Array("i", len(self.lanes), lock=False)     # 1 while the lane runs a step
        self.extra = ctx.Array("i", len(self.lanes), lock=False)    # spare cores the lane holds now
        self.lock = ctx.Lock()

    def _i(self, lane: str) -> int:
        return self.lanes.index(lane)

    def start(self, lane: str, stop=None, poll_s: float = 1.0) -> bool:
        """The lane's own core for its step, once one is free (busy + lent <= total). False when `stop` (an
        Event) was set while it waited: the step doesn't run."""
        while True:
            with self.lock:
                i = self._i(lane)
                if self.busy[i] or self.free() >= 1:
                    self.busy[i] = 1
                    return True
            if stop is not None and stop.wait(poll_s):
                return False
            if stop is None:
                time.sleep(poll_s)

    def stop(self, lane: str) -> None:
        """The lane's step ended (or the lane died: the coordinator calls this): its cores are free again."""
        with self.lock:
            i = self._i(lane)
            self.busy[i] = 0
            self.extra[i] = 0

    def free(self) -> int:
        return max(0, self.total.value - sum(self.busy) - sum(self.extra))

    def take(self, lane: str, k: int) -> int:
        """Up to `k` spare cores for `lane`, as many as are free now (never below 0)."""
        if k <= 0:
            return 0
        with self.lock:
            n = min(int(k), self.free())
            self.extra[self._i(lane)] += n
            return n

    def give_back(self, lane: str, n: int) -> None:
        if n > 0:
            with self.lock:
                i = self._i(lane)
                self.extra[i] = max(0, self.extra[i] - n)

    def set_total(self, total: int) -> None:
        with self.lock:
            self.total.value = max(1, int(total))

    def snapshot(self) -> dict[str, int]:
        """{lane: cores in use (0 idle, 1 its own, more with spare ones)}."""
        with self.lock:
            return {name: (1 + self.extra[i]) if self.busy[i] else 0 for i, name in enumerate(self.lanes)}


_LANE: tuple[CoreBudget, str] | None = None


def set_lane(budget: CoreBudget | None, lane: str | None) -> None:
    """In a lane process: every pool.run of this process asks `budget` for its spare cores."""
    global _LANE
    _LANE = (budget, lane) if budget is not None and lane else None


def lane() -> str | None:
    return _LANE[1] if _LANE else None


def extra(k: int) -> int:
    """Spare cores granted for one batch (beside the lane's own): k outside the lanes."""
    if _LANE is None:
        return max(0, int(k))
    return _LANE[0].take(_LANE[1], k)


def give_back(n: int) -> None:
    if _LANE is not None:
        _LANE[0].give_back(_LANE[1], n)
