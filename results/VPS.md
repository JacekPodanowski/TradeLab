# VPS · 2026-10-27 08:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 46m · restarts 4 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 15h · restarts 0 · CPU 5.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 49m · restarts 39 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 15h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 31m · restarts 140 · CPU 1.9% · mem 423 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 5h 49m · restarts 4 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 5h 49m · restarts 4 · CPU 0.0% · mem 134 MiB of 256 MiB (52%)
- **research** running · up 5h 48m · restarts 4 · CPU 116.9% · mem 2535 MiB of 4096 MiB (62%)
- **trader** running (healthy) · up 18h 34m · restarts 0 · CPU 10.2% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.7 of 95.8 GB used

## Checkout
- main @ 38a2c50 (code 7b0a69d) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-27 08:01 UTC (0m ago) · HEAD last moved 10-27 07:57 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 08:01 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-27 08:00 UTC (1m ago), exit 0, 3.9 s
- trader_autodeploy: last 10-27 07:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 08:01 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 250 task(s), about 0.1 h · status 10-27 08:02 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T08:02:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"7b0a69d","commit":"38a2c50","head_moved":"2026-10-27T07:57:58+00:00","last_fetch":"2026-10-27T08:01:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.4,"restarts":4,"service":"analyzer","state":"running","uptime_s":20765},{"commit":null,"cpu_pct":5.71,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":747400},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":39,"service":"dashboard","state":"running","uptime_s":20952},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.9,"restarts":0,"service":"db","state":"running","uptime_s":747400},{"commit":null,"cpu_pct":1.95,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":423.4,"restarts":140,"service":"harvester","state":"running","uptime_s":1872},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":20952},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":133.5,"restarts":4,"service":"lab-sync","state":"running","uptime_s":20959},{"commit":null,"cpu_pct":116.86,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2535.4,"restarts":4,"service":"research","state":"running","uptime_s":20935},{"commit":"efc9857b8379","cpu_pct":10.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.0,"restarts":0,"service":"trader","state":"running","uptime_s":66865}],"cron":{"lab_ops":{"at":"2026-10-27T08:01:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-27T08:00:05+00:00","exit":0,"seconds":3.9},"trader_autodeploy":{"at":"2026-10-27T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.7},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":250,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T08:02:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T08:01:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
