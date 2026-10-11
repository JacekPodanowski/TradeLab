"""research/scheduler.Processes on real worker processes: one core's task stopped alone (cancel_one, the PC helper's
shedding, T-100) while the others go on, and all of them (cancel, Sleep)."""
import pickle
import time

from tradelab.research import progress
from tradelab.research.scheduler import Processes


def spin(n):
    """Runs until stopped, then saves its place."""
    i = 0
    while True:
        try:
            progress.part(i % 10, 10)
        except progress.Cancelled:
            raise progress.Cancelled({"at": n})
        i += 1
        time.sleep(0.01)


def results(ex, want, wait_s=20):
    got, end = {}, time.monotonic() + wait_s
    while len(got) < want and time.monotonic() < end:
        for msg in ex.poll(0.2):
            if msg[0] == "done":
                got[msg[1]] = pickle.loads(msg[3])
    return got


def test_one_core_stops_alone_then_all_stop_and_a_resumed_core_runs_again():
    ex = Processes(0)
    try:
        ex.submit(1, 1, spin, (1,))
        ex.submit(2, 2, spin, (2,))
        ex.cancel_one(1)
        assert results(ex, 1) == {1: ("cancelled", {"at": 1})}       # core 2 goes on
        ex.cancel()
        ex.resume()                                                  # a VPS resume doesn't undo cancel_one ...
        assert ex.stops[1].is_set() and not ex.stops[2].is_set()
        ex.cancel()
        assert results(ex, 1) == {2: ("cancelled", {"at": 2})}
        ex.resume()
        ex.resume_one(1)                                             # ... resume_one does
        ex.submit(1, 3, spin, (3,))
        assert results(ex, 1, wait_s=1.5) == {}                      # it runs again
        ex.cancel_one(1)
        assert results(ex, 1) == {1: ("cancelled", {"at": 3})}
    finally:
        ex.close(grace_s=2)
