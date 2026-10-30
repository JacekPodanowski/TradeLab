# VPS · 2026-10-30 08:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 9h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 15h · restarts 0 · CPU 3.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 9h · restarts 50 · CPU 22.6% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 15h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 51m · restarts 14 · CPU 7.8% · mem 427 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1d 9h · restarts 15 · CPU 52.3% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 9h · restarts 15 · CPU 0.0% · mem 186 MiB of 320 MiB (58%)
- **research** running · up 1d 9h · restarts 15 · CPU 0.0% · mem 819 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 18h · restarts 0 · CPU 5.5% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.2 of 95.8 GB used

## Checkout
- main @ 87c0338 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 08:13 UTC (0m ago) · HEAD last moved 10-30 07:59 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 08:13 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-30 08:10 UTC (3m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-30 08:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 08:13 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 08:12 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T08:14:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"87c0338","head_moved":"2026-10-30T07:59:32+00:00","last_fetch":"2026-10-30T08:13:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.7,"restarts":15,"service":"analyzer","state":"running","uptime_s":122150},{"commit":null,"cpu_pct":3.93,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1007318},{"commit":null,"cpu_pct":22.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":122327},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.2,"restarts":0,"service":"db","state":"running","uptime_s":1007318},{"commit":null,"cpu_pct":7.84,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":426.6,"restarts":14,"service":"harvester","state":"running","uptime_s":3111},{"commit":null,"cpu_pct":52.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":122365},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":186.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":122380},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":818.8,"restarts":15,"service":"research","state":"running","uptime_s":122326},{"commit":"efc9857b8379","cpu_pct":5.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.5,"restarts":0,"service":"trader","state":"running","uptime_s":326784}],"cron":{"lab_ops":{"at":"2026-10-30T08:13:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-30T08:10:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-30T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T08:12:24+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T08:13:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
