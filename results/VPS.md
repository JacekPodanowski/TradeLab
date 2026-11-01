# VPS · 2026-11-01 03:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 56m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 57m · restarts 51 · CPU 0.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 10h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 4h 5m · restarts 11 · CPU 63.1% · mem 503 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 4h 58m · restarts 16 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 4h 58m · restarts 16 · CPU 0.0% · mem 160 MiB of 512 MiB (31%)
- **research** running · up 4h 57m · restarts 16 · CPU 294.0% · mem 991 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 13h · restarts 0 · CPU 0.5% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ 9f84454 (code 00e5eba) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 11-01 03:02 UTC (0m ago) · HEAD last moved 11-01 02:49 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 03:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 03:00 UTC (2m ago), exit 0, 3.3 s
- trader_autodeploy: last 11-01 02:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 03:02 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 175b27ce1c43 · Lab 175b27ce1c43 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 03:00 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T03:03:03+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"00e5eba","commit":"9f84454","head_moved":"2026-11-01T02:49:36+00:00","last_fetch":"2026-11-01T03:02:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":17809},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1161460},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.5,"restarts":51,"service":"dashboard","state":"running","uptime_s":17853},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":1161460},{"commit":null,"cpu_pct":63.14,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":502.8,"restarts":11,"service":"harvester","state":"running","uptime_s":14747},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.1,"restarts":16,"service":"lab-api","state":"running","uptime_s":17893},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":159.5,"restarts":16,"service":"lab-sync","state":"running","uptime_s":17905},{"commit":null,"cpu_pct":294.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":990.7,"restarts":16,"service":"research","state":"running","uptime_s":17876},{"commit":"efc9857b8379","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.0,"restarts":0,"service":"trader","state":"running","uptime_s":480926}],"cron":{"lab_ops":{"at":"2026-11-01T03:02:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T03:00:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-11-01T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T03:00:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"175b27ce1c43","bundle_pending":null,"lab_bundle":"175b27ce1c43","last_ok":"2026-11-01T03:02:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
