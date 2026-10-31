# VPS · 2026-10-31 09:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 10h · restarts 15 · CPU 0.0% · mem 40 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 12d 16h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 11h · restarts 50 · CPU 0.5% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 16h · restarts 0 · CPU 0.0% · mem 24 MiB of 128 MiB (19%)
- **harvester** running · up 39m · restarts 2 · CPU 3.0% · mem 485 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 2d 11h · restarts 15 · CPU 0.4% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 11h · restarts 15 · CPU 0.0% · mem 241 MiB of 384 MiB (63%)
- **research** running · up 2d 11h · restarts 15 · CPU 104.7% · mem 2189 MiB of 4096 MiB (53%)
- **trader** running (healthy) · up 4d 19h · restarts 0 · CPU 1.0% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.7 of 95.8 GB used

## Checkout
- main @ 3840788 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 09:17 UTC (0m ago) · HEAD last moved 10-31 09:04 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 09:17 UTC (1m ago), exit 0, 1.3 s
- lab_watchdog: last 10-31 09:15 UTC (3m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-31 09:07 UTC (11m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 09:17 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5584407e6909 · Lab 5584407e6909 · the same

## Research
- ON (default: default on) · queue 14 task(s), about 0.0 h · status 10-31 09:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T09:18:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"3840788","head_moved":"2026-10-31T09:04:37+00:00","last_fetch":"2026-10-31T09:17:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":40.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":212394},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1097561},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":212570},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":24.3,"restarts":0,"service":"db","state":"running","uptime_s":1097561},{"commit":null,"cpu_pct":2.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":485.0,"restarts":2,"service":"harvester","state":"running","uptime_s":2376},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":212609},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":240.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":212623},{"commit":null,"cpu_pct":104.66,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2189.3,"restarts":15,"service":"research","state":"running","uptime_s":212569},{"commit":"efc9857b8379","cpu_pct":1.02,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.5,"restarts":0,"service":"trader","state":"running","uptime_s":417027}],"cron":{"lab_ops":{"at":"2026-10-31T09:17:02+00:00","exit":0,"seconds":1.3},"lab_watchdog":{"at":"2026-10-31T09:15:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-31T09:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":14,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T09:17:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5584407e6909","bundle_pending":null,"lab_bundle":"5584407e6909","last_ok":"2026-10-31T09:17:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
