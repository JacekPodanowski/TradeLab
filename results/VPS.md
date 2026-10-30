# VPS · 2026-10-30 01:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 8h · restarts 0 · CPU 4.8% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 1d 2h · restarts 50 · CPU 0.2% · mem 60 MiB of 256 MiB (23%)
- **db** running (healthy) · up 11d 8h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 1h 22m · restarts 11 · CPU 4.5% · mem 456 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 2h · restarts 15 · CPU 0.3% · mem 54 MiB of 192 MiB (28%)
- **lab-sync** running · up 1d 2h · restarts 15 · CPU 30.3% · mem 176 MiB of 320 MiB (55%)
- **research** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 758 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 117.0% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.9 of 95.8 GB used

## Checkout
- main @ f46f355 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-30 01:05 UTC (-1m ago) · HEAD last moved 10-30 00:54 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 01:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 01:05 UTC (-1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-30 00:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 01:05 UTC (-1m ago)) · broker connected · 26 position(s), 0 order(s)
- bundle: Trader 09861fa2346a · Lab 09861fa2346a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 01:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T01:05:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"f46f355","head_moved":"2026-10-30T00:54:27+00:00","last_fetch":"2026-10-30T01:05:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":96411},{"commit":null,"cpu_pct":4.82,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":981579},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":59.7,"restarts":50,"service":"dashboard","state":"running","uptime_s":96587},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.7,"restarts":0,"service":"db","state":"running","uptime_s":981579},{"commit":null,"cpu_pct":4.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":456.1,"restarts":11,"service":"harvester","state":"running","uptime_s":4929},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":54.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":96626},{"commit":null,"cpu_pct":30.28,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":176.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":96640},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":758.4,"restarts":15,"service":"research","state":"running","uptime_s":96586},{"commit":"efc9857b8379","cpu_pct":116.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":301044}],"cron":{"lab_ops":{"at":"2026-10-30T01:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T01:05:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-30T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T01:05:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"09861fa2346a","bundle_pending":null,"lab_bundle":"09861fa2346a","last_ok":"2026-10-30T01:05:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":26,"role":"primary"}}
```
