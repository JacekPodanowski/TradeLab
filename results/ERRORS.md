# VPS errors, last 24h
Written 2026-10-12 12:52 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

4 group(s), 5 error(s) in total.

## 1. tradelab-research · 1× · first 2026-10-12 01:36:30 UTC · last 2026-10-12 01:36:30 UTC
```text
    self._send(500, f"{type(e).__name__}: {e}"[:300].encode(), "text/plain")
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/research/remote.py", line 294, in _send
    self.end_headers()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 553, in end_headers
    self.flush_headers()
    ~~~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 557, in flush_headers
    self.wfile.write(b"".join(self._headers_buffer))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/socketserver.py", line 845, in write
    self._sock.sendall(b)
    ~~~~~~~~~~~~~~~~~~^^^
BrokenPipeError: [Errno 32] Broken pipe
```

## 2. tradelab-research · 1× · first 2026-10-12 01:36:30 UTC · last 2026-10-12 01:36:30 UTC
```text
2026-10-12 01:36:30,745 ERROR <hidden>.research: helper link /helper/bars: [Errno 104] Connection reset by peer
    self._send(200, pickle.dumps(out))
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/research/remote.py", line 294, in _send
    self.end_headers()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 553, in end_headers
    self.flush_headers()
    ~~~~~~~~~~~~~~~~~~^^
  File "/usr/local/lib/python3.13/http/server.py", line 557, in flush_headers
    self.wfile.write(b"".join(self._headers_buffer))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/socketserver.py", line 845, in write
    self._sock.sendall(b)
    ~~~~~~~~~~~~~~~~~~^^^
ConnectionResetError: [Errno 104] Connection reset by peer
```

## 3. tradelab-research · 1× · first 2026-10-12 00:19:06 UTC · last 2026-10-12 00:19:06 UTC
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

## 4. tradelab-research · 2× · first 2026-10-11 19:23:22 UTC · last 2026-10-11 19:23:54 UTC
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
