# VPS · 2026-11-01 16:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4m · restarts 0 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 13d 23h · restarts 0 · CPU 29.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 18h 19m · restarts 51 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 23h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 1h 2m · restarts 19 · CPU 4.8% · mem 455 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 4m · restarts 0 · CPU 14.8% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 4m · restarts 0 · CPU 0.0% · mem 78 MiB of 256 MiB (31%)
- **research** running · up 4m · restarts 0 · CPU 130.9% · mem 1383 MiB of 4096 MiB (34%)
- **trader** running (healthy) · up 4m · restarts 0 · CPU 17.9% · mem 73 MiB of 512 MiB (14%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.5 of 95.8 GB used

## Checkout
- main @ eeeffbe (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 16:24 UTC (0m ago) · HEAD last moved 11-01 16:21 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 16:24 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 16:25 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-01 16:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 16:24 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 71 task(s), about 0.0 h · status 11-01 16:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T16:25:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"eeeffbe","head_moved":"2026-11-01T16:21:06+00:00","last_fetch":"2026-11-01T16:24:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":0,"service":"analyzer","state":"running","uptime_s":247},{"commit":null,"cpu_pct":29.67,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1209582},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":65975},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.5,"restarts":0,"service":"db","state":"running","uptime_s":1209582},{"commit":null,"cpu_pct":4.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":455.4,"restarts":19,"service":"harvester","state":"running","uptime_s":3724},{"commit":null,"cpu_pct":14.77,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.6,"restarts":0,"service":"lab-api","state":"running","uptime_s":247},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":78.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":247},{"commit":null,"cpu_pct":130.94,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1383.4,"restarts":0,"service":"research","state":"running","uptime_s":247},{"commit":"efc9857b8379","cpu_pct":17.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":73.0,"restarts":0,"service":"trader","state":"running","uptime_s":247}],"cron":{"lab_ops":{"at":"2026-11-01T16:24:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T16:25:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-01T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":71,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T16:24:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T16:24:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
