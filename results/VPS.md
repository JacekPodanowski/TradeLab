# VPS · 2026-10-30 15:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 16h · restarts 15 · CPU 3.5% · mem 177 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 16h · restarts 50 · CPU 0.9% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 11d 22h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 1h 2m · restarts 19 · CPU 3.2% · mem 444 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1d 16h · restarts 15 · CPU 8.3% · mem 23 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 16h · restarts 15 · CPU 0.0% · mem 201 MiB of 320 MiB (63%)
- **research** running · up 1d 16h · restarts 15 · CPU 0.1% · mem 826 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 4d 1h · restarts 0 · CPU 5.0% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ aa050e4 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 15:10 UTC (0m ago) · HEAD last moved 10-30 15:01 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 15:10 UTC (0m ago), exit 0, 0.0 s
- lab_watchdog: last 10-30 15:10 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-30 15:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 15:09 UTC (1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 15:11 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T15:11:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"aa050e4","head_moved":"2026-10-30T15:01:33+00:00","last_fetch":"2026-10-30T15:10:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":3.55,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":177.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":147171},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":1032338},{"commit":null,"cpu_pct":0.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.5,"restarts":50,"service":"dashboard","state":"running","uptime_s":147347},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.7,"restarts":0,"service":"db","state":"running","uptime_s":1032338},{"commit":null,"cpu_pct":3.21,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":443.6,"restarts":19,"service":"harvester","state":"running","uptime_s":3766},{"commit":null,"cpu_pct":8.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":22.6,"restarts":15,"service":"lab-api","state":"running","uptime_s":147386},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":201.4,"restarts":15,"service":"lab-sync","state":"running","uptime_s":147400},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":826.5,"restarts":15,"service":"research","state":"running","uptime_s":147346},{"commit":"efc9857b8379","cpu_pct":4.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":351804}],"cron":{"lab_ops":{"at":"2026-10-30T15:10:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-30T15:10:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-30T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T15:11:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T15:09:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
