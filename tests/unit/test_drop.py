"""A version drops a track its parent proves bad (strategy/drop.py, validate's _drop): the evidence rule, the only-change
rule, and that a drop is refused when the parent's rows don't show the track below 0 on 3Y, 5Y and 10Y."""
import copy
import shutil
from pathlib import Path

import yaml

from tradelab.strategy import drop as D
from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
FAM = "london_breakout"
HEAD = "variant,symbol,tf,period,n,e,ci_lo,ci_hi\n"


def repo(tmp_path, rows=None):
    """A repo with config/ and london_breakout v1 (EURUSD on M5 and M15), and its backfill rows as given."""
    root = tmp_path / "repo"
    shutil.copytree(ROOT / "config", root / "config")
    doc = yaml.safe_load((ROOT / "strategies" / "archive" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    doc["market"]["symbols"] = ["EURUSD"]
    doc["meta"]["description"] = "[GENERAL] Works on: EURUSD.\nThe London breakout (a test copy)."
    d = root / "strategies" / FAM
    d.mkdir(parents=True)
    (d / "v1.tsf.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    if rows is not None:
        (root / "results" / "data").mkdir(parents=True)
        (root / "results" / "data" / "backtests.csv").write_text(HEAD + "".join(rows), encoding="utf-8")
    return root


def row(track, per, n=150, hi=-0.01, variant=f"{FAM}@v1"):
    sym, tf = track.split("@")
    return f"{variant},{sym},{tf},{per},{n},-0.05,-0.2,{hi}\n"


def proven(track="EURUSD@M15", **over):
    """Rows that prove the track bad on 3Y, 5Y and 10Y; `over` maps a period to a row's (n, hi)."""
    out = []
    for per in ("3Y", "5Y", "10Y"):
        n, hi = over.get(per, (150, -0.01))
        out.append(row(track, per, n=n, hi=hi))
    return out


def child(root, changes=None, avoid=("EURUSD@M15",), extra=None):
    """Write london_breakout v2 that drops `avoid`; its lineage names the drop (and `extra` as another change)."""
    doc = yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    doc["meta"]["version"] = 2
    doc["meta"]["lineage"] = {"parent": f"{FAM}@v1", "origin": "lab", "changes": [
        {"path": "market.avoid", "from": [], "to": list(avoid)}]}
    if extra:
        doc["meta"]["lineage"]["changes"].append(extra)
    doc["market"].pop("avoid", None)                           # the copy inherits the parent's list: set it fresh
    if avoid:
        doc["market"]["avoid"] = list(avoid)
    d = root / "strategies" / FAM
    path = d / "v2.tsf.yaml"
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return path


def codes(rep):
    return [i.code for i in rep.issues if i.code.startswith(("E_DROP", "W_ONE"))]


def test_a_track_proven_bad_on_every_period_can_be_dropped(tmp_path):
    root = repo(tmp_path, proven())
    rep = validate_file(child(root), root=root)
    assert rep.ok and codes(rep) == []


def test_one_period_whose_interval_reaches_zero_refuses_the_drop(tmp_path):
    root = repo(tmp_path, proven(**{"5Y": (150, 0.02)}))
    rep = validate_file(child(root), root=root)
    assert not rep.ok and "E_DROP_EVIDENCE" in codes(rep)
    assert "5Y: the 90% interval reaches +0.020R" in str([i.message for i in rep.issues])


def test_fewer_than_100_trades_on_one_period_refuses_the_drop(tmp_path):
    root = repo(tmp_path, proven(**{"10Y": (99, -0.05)}))
    rep = validate_file(child(root), root=root)
    assert "E_DROP_EVIDENCE" in codes(rep)
    assert "10Y: 99 trades" in str([i.message for i in rep.issues])


def test_no_backfill_rows_yet_refuses_the_drop(tmp_path):
    root = repo(tmp_path)
    rep = validate_file(child(root), root=root)
    assert "E_DROP_EVIDENCE" in codes(rep) and "no backfill row yet" in str([i.message for i in rep.issues])


def test_the_drop_must_be_the_versions_only_change(tmp_path):
    root = repo(tmp_path, proven())
    extra = {"path": "params.rr", "from": 1.5, "to": 1.75}
    rep = validate_file(child(root, extra=extra), root=root)
    assert "E_DROP_ONLY" in codes(rep)
    assert "also params.rr" in str([i.message for i in rep.issues])


def test_a_track_the_parent_does_not_trade_refuses_the_drop(tmp_path):
    root = repo(tmp_path, proven("GBPUSD@M15"))
    rep = validate_file(child(root, avoid=("GBPUSD@M15",)), root=root)
    assert "E_DROP_TRACK" in codes(rep)


def test_a_version_cannot_bring_back_a_track_its_parent_drops(tmp_path):
    root = repo(tmp_path, proven())
    parent = root / "strategies" / FAM / "v1.tsf.yaml"
    doc = yaml.safe_load(parent.read_text(encoding="utf-8"))
    doc["market"]["avoid"] = ["EURUSD@M15"]
    parent.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    rep = validate_file(child(root, avoid=()), root=root)
    assert "E_DROP_ONLY" in codes(rep)


def test_added_lists_only_the_tracks_the_parent_still_trades():
    parent = {"market": {"avoid": ["A@H1"]}}
    version = {"market": {"avoid": ["A@H1", "B@H4"]}}
    assert D.added(version, parent) == ["B@H4"]


def test_judge_reads_only_its_own_variant_and_track(tmp_path):
    root = repo(tmp_path, proven() + [row("EURUSD@M15", "3Y", variant="other@v1", hi=-0.5)])
    rows = D.evidence(root)
    assert D.judge(rows, f"{FAM}@v1", "EURUSD@M15") == []
    assert D.judge(rows, "other@v1", "EURUSD@M15") == ["5Y: no backfill row yet", "10Y: no backfill row yet"]


def test_a_version_without_a_drop_is_not_checked(tmp_path):
    root = repo(tmp_path)
    doc = yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    doc["meta"]["version"] = 2
    doc["meta"]["lineage"] = {"parent": f"{FAM}@v1", "origin": "lab",
                              "changes": [{"path": "params.rr", "from": 1.5, "to": 1.75}]}
    doc["params"]["rr"] = 1.75
    path = root / "strategies" / FAM / "v2.tsf.yaml"
    path.write_text(yaml.safe_dump(copy.deepcopy(doc), sort_keys=False), encoding="utf-8")
    rep = validate_file(path, root=root)
    assert not [c for c in codes(rep) if c.startswith("E_DROP")]
