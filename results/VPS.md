# VPS · 2026-11-01 09:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 53m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 16h · restarts 0 · CPU 70.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 54m · restarts 51 · CPU 1.2% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 16h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 23m · restarts 14 · CPU 41.9% · mem 412 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 10h 55m · restarts 16 · CPU 4.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 10h 55m · restarts 16 · CPU 0.0% · mem 152 MiB of 512 MiB (30%)
- **research** running · up 10h 54m · restarts 16 · CPU 225.6% · mem 2765 MiB of 4096 MiB (68%)
- **trader** running (healthy) · up 5d 19h · restarts 0 · CPU 119.8% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ 63522c6 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 08:59 UTC (0m ago) · HEAD last moved 11-01 08:53 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 08:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 09:00 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 11-01 08:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 08:59 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62feeeb368d · Lab b62feeeb368d · the same

## Research
- ON (default: default on) · queue 33 task(s), about 0.0 h · status 11-01 09:00 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T09:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"63522c6","head_moved":"2026-11-01T08:53:27+00:00","last_fetch":"2026-11-01T08:59:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":39229},{"commit":null,"cpu_pct":70.74,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1182880},{"commit":null,"cpu_pct":1.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.1,"restarts":51,"service":"dashboard","state":"running","uptime_s":39273},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1182880},{"commit":null,"cpu_pct":41.94,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":412.5,"restarts":14,"service":"harvester","state":"running","uptime_s":1421},{"commit":null,"cpu_pct":4.37,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":39313},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":152.2,"restarts":16,"service":"lab-sync","state":"running","uptime_s":39325},{"commit":null,"cpu_pct":225.58,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2764.8,"restarts":16,"service":"research","state":"running","uptime_s":39296},{"commit":"efc9857b8379","cpu_pct":119.77,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.1,"restarts":0,"service":"trader","state":"running","uptime_s":502346}],"cron":{"lab_ops":{"at":"2026-11-01T08:59:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T09:00:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-11-01T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":33,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T09:00:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62feeeb368d","bundle_pending":null,"lab_bundle":"b62feeeb368d","last_ok":"2026-11-01T08:59:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
