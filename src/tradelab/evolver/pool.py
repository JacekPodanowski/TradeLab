"""Parallel backtests for the evolver (T-15): one step runs a batch of units side by side, then returns.

    run(jobs, workers, fn=None, cache=None, root=None, data=None) -> [(kind, result, seconds)]

`jobs` are (doc, symbol, tf, start ISO, end ISO), optionally with a 6th item, a dict of keyword arguments for the
backtest (a research job's `costs`). Used by the evolver, the backfill, research jobs and the Formationer. Each result is ("ok", the backtest's summary, s), ("spec", the
SpecError's text, s) or ("error", "<type>: <text>", s), in the order of `jobs`, so a batch gives exactly what the
same units would give one by one. With one worker or one job everything runs here, with the caller's `fn` and
`cache` (the tests' fakes, the old behaviour). Otherwise a process pool: `forkserver` on Linux (the research
worker runs the evolver in a thread, and forking a threaded process can deadlock), `spawn` elsewhere. Each child
opens the Lab's bar cache once (`backtest.run.default_cache`). `fn` must then be picklable (a module-level
function or object); None = the real `backtest.run.backtest`.
"""
from __future__ import annotations

import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool
from datetime import datetime
from pathlib import Path

_POOL: ProcessPoolExecutor | None = None
_SIZE = 0
_CHILD_CACHE: dict = {}


def _one(fn, cache, job) -> tuple[str, object, float]:
    from ..strategy.spec import SpecError
    doc, sym, tf, a, b, *more = job
    kw = more[0] if more else {}
    t = time.time()
    try:
        return "ok", fn(doc, sym, tf, datetime.fromisoformat(a), datetime.fromisoformat(b), cache=cache, **kw), time.time() - t
    except SpecError as e:
        return "spec", str(e), time.time() - t
    except Exception as e:                                  # no bars, a broken cache: the search decides
        return "error", f"{type(e).__name__}: {e}"[:300], time.time() - t


def _child(fn, root, data, job):
    """In a pool process: the real backtest with this process's own bar cache, or the caller's picklable fn."""
    cache = None
    if fn is None:
        from ..backtest.run import backtest, default_cache
        key = (root, data)
        if key not in _CHILD_CACHE:
            _CHILD_CACHE[key] = default_cache(Path(root) if root else None, Path(data) if data else None)
        fn, cache = backtest, _CHILD_CACHE[key]
    return _one(fn, cache, job)


def _pool(workers: int) -> ProcessPoolExecutor:
    global _POOL, _SIZE
    if _POOL is None or _SIZE != workers:
        if _POOL is not None:
            _POOL.shutdown(wait=False, cancel_futures=True)
        ctx = mp.get_context("forkserver" if "forkserver" in mp.get_all_start_methods() else "spawn")
        _POOL, _SIZE = ProcessPoolExecutor(max_workers=workers, mp_context=ctx), workers
    return _POOL


def shutdown() -> None:
    global _POOL, _SIZE
    if _POOL is not None:
        _POOL.shutdown(wait=True, cancel_futures=True)
    _POOL, _SIZE = None, 0


def run(jobs: list[tuple], workers: int, fn=None, cache=None, root: Path | None = None,
        data: Path | None = None) -> list[tuple[str, object, float]]:
    if not jobs:
        return []
    from ..research import cores
    got = cores.extra(min(workers, len(jobs)) - 1) if workers > 1 and len(jobs) > 1 else 0
    workers = 1 + got                                      # in a research lane: its own core + the spare ones it got
    try:
        if workers <= 1:
            if fn is None:
                from ..backtest.run import backtest as fn
            return [_one(fn, cache, j) for j in jobs]
        r, d = (str(root) if root else None), (str(data) if data else None)
        try:
            futs = [_pool(workers).submit(_child, fn, r, d, j) for j in jobs]
            return [f.result() for f in futs]
        except BrokenProcessPool:                          # a child died (out of memory?): start a fresh pool next time
            shutdown()
            raise
    finally:
        cores.give_back(got)
