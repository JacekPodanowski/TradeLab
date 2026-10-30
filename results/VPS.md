# VPS · 2026-10-30 18:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 20h · restarts 50 · CPU 0.1% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 1h 9m · restarts 21 · CPU 4.0% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1d 20h · restarts 15 · CPU 2.2% · mem 24 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 20h · restarts 15 · CPU 0.0% · mem 189 MiB of 320 MiB (59%)
- **research** running · up 1d 20h · restarts 15 · CPU 123.0% · mem 1107 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 4d 4h · restarts 0 · CPU 21.8% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.1 of 95.8 GB used

## Checkout
- main @ fa7b051 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 18:17 UTC (0m ago) · HEAD last moved 10-30 18:10 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 18:17 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-30 18:15 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-30 18:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 18:17 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 18:16 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T18:18:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"fa7b051","head_moved":"2026-10-30T18:10:07+00:00","last_fetch":"2026-10-30T18:17:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":158390},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1043558},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.7,"restarts":50,"service":"dashboard","state":"running","uptime_s":158567},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.6,"restarts":0,"service":"db","state":"running","uptime_s":1043558},{"commit":null,"cpu_pct":3.98,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":378.1,"restarts":21,"service":"harvester","state":"running","uptime_s":4155},{"commit":null,"cpu_pct":2.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":24.0,"restarts":15,"service":"lab-api","state":"running","uptime_s":158605},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":189.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":158620},{"commit":null,"cpu_pct":123.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1106.9,"restarts":15,"service":"research","state":"running","uptime_s":158566},{"commit":"efc9857b8379","cpu_pct":21.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.6,"restarts":0,"service":"trader","state":"running","uptime_s":363024}],"cron":{"lab_ops":{"at":"2026-10-30T18:17:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-30T18:15:04+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-30T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T18:16:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T18:17:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
