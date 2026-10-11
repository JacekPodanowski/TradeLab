"""The Cores card's PC columns agree with the work line's PC count (lab_pages.pc_columns, merge_local)."""
from tradelab.dashboard import lab_pages

TASK = {"id": "t1", "lane": "evolver", "title": "evolver rsi_trend_pullback@v1 variants"}


def cores():
    return [{"n": 1, "pc": False, "now": dict(TASK, id="v1"), "now_times": ""},
            {"n": 5, "pc": True, "now": dict(TASK), "now_times": " · PC ~5 min"},
            {"n": 6, "pc": True, "now": dict(TASK, id="t2"), "now_times": ""}]


def test_pc_asleep_frees_its_columns_vps_cores_untouched():
    out = lab_pages.pc_columns(cores(), {"busy": 0, "cores": 8})
    assert out[0]["now"]["id"] == "v1"
    assert out[1]["now"] is None and out[2]["now"] is None


def test_pc_keeps_as_many_tasks_as_it_runs():
    out = lab_pages.pc_columns(cores(), {"busy": 1, "cores": 8})
    assert out[1]["now"]["id"] == "t1" and out[2]["now"] is None


def test_merge_local_applies_it():
    ctx = {"cores": cores(), "cores_v": "r.1.1"}
    work = {"vps": {}, "pc": {"busy": 0, "cores": 8, "why": "asleep"}, "text": "VPS 1/4 · PC 0/8"}
    out = lab_pages.merge_local(ctx, lambda c: {"work": work})
    assert [c["now"] is not None for c in out["cores"]] == [True, False, False]
    assert out["cores_v"] == "r.1.1|VPS 1/4 · PC 0/8"
