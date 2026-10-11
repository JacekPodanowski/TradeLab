# VPS errors, last 24h
Written 2026-10-11 20:49 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 2 error(s) in total.

## 1. tradelab-research · 2× · first 2026-10-11 19:23:22 UTC · last 2026-10-11 19:23:54 UTC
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
