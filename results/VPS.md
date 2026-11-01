# VPS · 2026-11-01 01:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 29m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 9h · restarts 0 · CPU 8.9% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 30m · restarts 51 · CPU 0.8% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 9h · restarts 0 · CPU 11.1% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 2h 38m · restarts 11 · CPU 21.0% · mem 436 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 3h 31m · restarts 16 · CPU 0.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 3h 31m · restarts 16 · CPU 105.7% · mem 141 MiB of 384 MiB (37%)
- **research** running · up 3h 30m · restarts 16 · CPU 0.0% · mem 420 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 5d 12h · restarts 0 · CPU 1.4% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 6963646 (code 00e5eba) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-01 01:36 UTC (-1m ago) · HEAD last moved 11-01 01:30 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 01:35 UTC (0m ago), exit 0, 2.0 s
- lab_watchdog: last 11-01 01:35 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 11-01 01:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 01:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader bf9212ea0c97 · Lab bf9212ea0c97 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 01:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T01:36:01+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"00e5eba","commit":"6963646","head_moved":"2026-11-01T01:30:51+00:00","last_fetch":"2026-11-01T01:36:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":12588},{"commit":null,"cpu_pct":8.93,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1156238},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":51,"service":"dashboard","state":"running","uptime_s":12631},{"commit":null,"cpu_pct":11.07,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":1156238},{"commit":null,"cpu_pct":20.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":436.1,"restarts":11,"service":"harvester","state":"running","uptime_s":9525},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.8,"restarts":16,"service":"lab-api","state":"running","uptime_s":12672},{"commit":null,"cpu_pct":105.67,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":140.6,"restarts":16,"service":"lab-sync","state":"running","uptime_s":12683},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":420.4,"restarts":16,"service":"research","state":"running","uptime_s":12654},{"commit":"efc9857b8379","cpu_pct":1.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.3,"restarts":0,"service":"trader","state":"running","uptime_s":475704}],"cron":{"lab_ops":{"at":"2026-11-01T01:35:04+00:00","exit":0,"seconds":2.0},"lab_watchdog":{"at":"2026-11-01T01:35:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-11-01T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T01:35:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bf9212ea0c97","bundle_pending":null,"lab_bundle":"bf9212ea0c97","last_ok":"2026-11-01T01:36:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
