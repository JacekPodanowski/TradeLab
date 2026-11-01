# VPS · 2026-11-01 08:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 42m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 43m · restarts 51 · CPU 0.3% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 16h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 12m · restarts 14 · CPU 2.7% · mem 437 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 10h 44m · restarts 16 · CPU 0.3% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 10h 44m · restarts 16 · CPU 0.0% · mem 153 MiB of 512 MiB (30%)
- **research** running · up 10h 43m · restarts 16 · CPU 109.2% · mem 2706 MiB of 4096 MiB (66%)
- **trader** running (healthy) · up 5d 19h · restarts 0 · CPU 0.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ f0cfb72 (code 00e5eba) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 08:48 UTC (0m ago) · HEAD last moved 11-01 08:37 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 08:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 08:45 UTC (4m ago), exit 0, 2.0 s
- trader_autodeploy: last 11-01 08:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 08:48 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62feeeb368d · Lab b62feeeb368d · the same

## Research
- ON (default: default on) · queue 86 task(s), about 0.0 h · status 11-01 08:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T08:49:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"00e5eba","commit":"f0cfb72","head_moved":"2026-11-01T08:37:42+00:00","last_fetch":"2026-11-01T08:48:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":38570},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1182221},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.1,"restarts":51,"service":"dashboard","state":"running","uptime_s":38614},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1182221},{"commit":null,"cpu_pct":2.73,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":437.0,"restarts":14,"service":"harvester","state":"running","uptime_s":762},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":38654},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":153.0,"restarts":16,"service":"lab-sync","state":"running","uptime_s":38666},{"commit":null,"cpu_pct":109.16,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2706.4,"restarts":16,"service":"research","state":"running","uptime_s":38636},{"commit":"efc9857b8379","cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":501686}],"cron":{"lab_ops":{"at":"2026-11-01T08:48:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T08:45:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-11-01T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":86,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T08:48:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62feeeb368d","bundle_pending":null,"lab_bundle":"b62feeeb368d","last_ok":"2026-11-01T08:48:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
