# VPS · 2026-11-01 04:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 46m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 47m · restarts 51 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 12h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 5h 55m · restarts 11 · CPU 2.2% · mem 456 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 6h 48m · restarts 16 · CPU 0.3% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 6h 48m · restarts 16 · CPU 0.1% · mem 140 MiB of 512 MiB (27%)
- **research** running · up 6h 47m · restarts 16 · CPU 0.0% · mem 662 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 5d 15h · restarts 0 · CPU 0.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.2 of 95.8 GB used

## Checkout
- main @ f271a0f (code 00e5eba) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-01 04:52 UTC (0m ago) · HEAD last moved 11-01 04:40 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 04:52 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 11-01 04:50 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 11-01 04:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 04:52 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 71f7a29da829 · Lab 71f7a29da829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 04:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T04:53:04+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"00e5eba","commit":"f271a0f","head_moved":"2026-11-01T04:40:13+00:00","last_fetch":"2026-11-01T04:52:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":24410},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1168061},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":24454},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1168061},{"commit":null,"cpu_pct":2.24,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":456.3,"restarts":11,"service":"harvester","state":"running","uptime_s":21348},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":24494},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":139.7,"restarts":16,"service":"lab-sync","state":"running","uptime_s":24506},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":661.9,"restarts":16,"service":"research","state":"running","uptime_s":24476},{"commit":"efc9857b8379","cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":487527}],"cron":{"lab_ops":{"at":"2026-11-01T04:52:01+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-11-01T04:50:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-11-01T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T04:52:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"71f7a29da829","bundle_pending":null,"lab_bundle":"71f7a29da829","last_ok":"2026-11-01T04:52:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
