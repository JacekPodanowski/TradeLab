from tradelab.idle import idle_wait, release_memory


def test_idle_wait_stretches_to_the_next_slot_but_never_below_the_poll_or_above_the_cap():
    assert idle_wait(30, 5) == 30
    assert idle_wait(30, 100) == 100
    assert idle_wait(30, 99999) == 300


def test_release_memory_runs_anywhere():
    release_memory()
