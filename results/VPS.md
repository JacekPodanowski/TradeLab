# VPS · 2026-10-30 13:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 14h · restarts 15 · CPU 0.0% · mem 177 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 14h · restarts 50 · CPU 0.3% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 11d 20h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 32m · restarts 18 · CPU 4.3% · mem 399 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 14h · restarts 15 · CPU 0.2% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 14h · restarts 15 · CPU 0.0% · mem 197 MiB of 320 MiB (62%)
- **research** running · up 1d 14h · restarts 15 · CPU 106.8% · mem 1093 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 3d 23h · restarts 0 · CPU 70.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ c7dd9fc (code 8e000b2) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-30 13:09 UTC (0m ago) · HEAD last moved 10-30 12:56 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 13:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 13:10 UTC (-1m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-30 13:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 13:09 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 13:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T13:10:01+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"8e000b2","commit":"c7dd9fc","head_moved":"2026-10-30T12:56:03+00:00","last_fetch":"2026-10-30T13:09:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":177.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":139911},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1025078},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.4,"restarts":50,"service":"dashboard","state":"running","uptime_s":140087},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.6,"restarts":0,"service":"db","state":"running","uptime_s":1025078},{"commit":null,"cpu_pct":4.31,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":399.0,"restarts":18,"service":"harvester","state":"running","uptime_s":1923},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":140126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":197.4,"restarts":15,"service":"lab-sync","state":"running","uptime_s":140140},{"commit":null,"cpu_pct":106.78,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1092.6,"restarts":15,"service":"research","state":"running","uptime_s":140086},{"commit":"efc9857b8379","cpu_pct":70.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.9,"restarts":0,"service":"trader","state":"running","uptime_s":344544}],"cron":{"lab_ops":{"at":"2026-10-30T13:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T13:10:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-30T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T13:09:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T13:09:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
