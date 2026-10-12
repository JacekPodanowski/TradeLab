# VPS errors, last 24h
Written 2026-10-12 01:27 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

2 group(s), 3 error(s) in total.

## 1. tradelab-research · 1× · first 2026-10-12 00:19:06 UTC · last 2026-10-12 00:19:06 UTC
```text
2026-10-12 00:19:06,690 ERROR [core 2] <hidden>.formations: formation outside_day_reversal failed
       ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/evidence/gates.py", line 176, in gate
    cfg = config(root, data)
  File "/repo/src/<hidden>/evidence/gates.py", line 165, in config
    cfg = load(root, data)
  File "/repo/src/<hidden>/evidence/config.py", line 153, in load
    validate(cfg)
    ~~~~~~~~^^^^^
  File "/repo/src/<hidden>/evidence/config.py", line 177, in validate
    check_steps(name, g["tier"], g.get("steps"))
    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/evidence/config.py", line 169, in check_steps
    raise EvidenceError(f"{name}: unknown method {st.get('method') if isinstance(st, dict) else st!r} "
                        f"(known: {', '.join(sorted(METHODS))})")
<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, floor, folds, halving, mean, neighbours, online_fdr, oos, paired, pbo, ratio, sequential)
```

## 2. tradelab-research · 2× · first 2026-10-11 19:23:22 UTC · last 2026-10-11 19:23:54 UTC
```text
2026-10-11 19:23:54,061 ERROR <hidden>.research: research evolver: planning failed: 'min_ratio'
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/evolver/climb.py", line 292, in _measure
    mine, old = self.trades(s, vid, period), self.trades(s, base, period)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ver = self.g(gate_name).test(Sample.trades(mine, base=Sample.trades(old)), family=s["family"],
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/evidence/gates.py", line 144, in test
    result, why, recs = run_steps(self.steps, sample if sample is not None else Sample(), c)
                        ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/evidence/gates.py", line 115, in run_steps
    st = METHODS[meth](sample, params, ctx)
  File "/repo/src/<hidden>/evidence/methods/climb.py", line 40, in climb_better
    z, need = float(p["z"]), float(p["year_share"])
                                           ^^^^^^^^
KeyError: 'min_ratio'
```
