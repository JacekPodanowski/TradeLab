# VPS · 2026-10-30 14:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 16h · restarts 15 · CPU 0.0% · mem 177 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 16h · restarts 50 · CPU 0.4% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 11d 22h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 18m · restarts 19 · CPU 59.0% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1d 16h · restarts 15 · CPU 2.5% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 16h · restarts 15 · CPU 0.0% · mem 198 MiB of 320 MiB (62%)
- **research** running · up 1d 16h · restarts 15 · CPU 0.1% · mem 826 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 4d 0h · restarts 0 · CPU 16.8% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ 83c6336 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 14:26 UTC (0m ago) · HEAD last moved 10-30 14:14 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 14:26 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 14:25 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-30 14:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 14:26 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 14:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T14:27:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"83c6336","head_moved":"2026-10-30T14:14:16+00:00","last_fetch":"2026-10-30T14:26:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":177.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":144530},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":1029698},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.5,"restarts":50,"service":"dashboard","state":"running","uptime_s":144707},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.6,"restarts":0,"service":"db","state":"running","uptime_s":1029698},{"commit":null,"cpu_pct":59.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.6,"restarts":19,"service":"harvester","state":"running","uptime_s":1126},{"commit":null,"cpu_pct":2.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":144745},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":198.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":144760},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":826.1,"restarts":15,"service":"research","state":"running","uptime_s":144706},{"commit":"efc9857b8379","cpu_pct":16.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.7,"restarts":0,"service":"trader","state":"running","uptime_s":349164}],"cron":{"lab_ops":{"at":"2026-10-30T14:26:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T14:25:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-30T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T14:26:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T14:26:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
