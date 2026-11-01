# VPS · 2026-11-01 12:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 14h 38m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 20h · restarts 0 · CPU 8.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 14h 39m · restarts 51 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 20h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 1h 8m · restarts 16 · CPU 7.8% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 14h 40m · restarts 16 · CPU 0.3% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 14h 40m · restarts 16 · CPU 0.0% · mem 157 MiB of 512 MiB (31%)
- **research** running · up 14h 39m · restarts 16 · CPU 0.0% · mem 888 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 5d 23h · restarts 0 · CPU 77.1% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.4 of 95.8 GB used

## Checkout
- main @ b25541b (code 00e5eba) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-01 12:44 UTC (0m ago) · HEAD last moved 11-01 12:34 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 12:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 12:45 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-01 12:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 12:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 12:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T12:45:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"00e5eba","commit":"b25541b","head_moved":"2026-11-01T12:34:45+00:00","last_fetch":"2026-11-01T12:44:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":189.4,"restarts":16,"service":"analyzer","state":"running","uptime_s":52730},{"commit":null,"cpu_pct":8.84,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1196380},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":51,"service":"dashboard","state":"running","uptime_s":52774},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1196380},{"commit":null,"cpu_pct":7.84,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":393.7,"restarts":16,"service":"harvester","state":"running","uptime_s":4084},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.6,"restarts":16,"service":"lab-api","state":"running","uptime_s":52814},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":156.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":52825},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":888.4,"restarts":16,"service":"research","state":"running","uptime_s":52796},{"commit":"efc9857b8379","cpu_pct":77.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.2,"restarts":0,"service":"trader","state":"running","uptime_s":515846}],"cron":{"lab_ops":{"at":"2026-11-01T12:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T12:45:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-01T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T12:44:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T12:44:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
