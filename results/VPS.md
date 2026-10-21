# VPS · 2026-10-21 00:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 9m · restarts 2 · CPU 0.0% · mem 144 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 2d 7h · restarts 0 · CPU 4.6% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 8m · restarts 15 · CPU 0.3% · mem 111 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 7h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 57m · restarts 0 · CPU 5.7% · mem 445 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 10h 9m · restarts 2 · CPU 1.5% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 10h 8m · restarts 3 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 10h 8m · restarts 3 · CPU 109.9% · mem 912 MiB of 5632 MiB (16%)
- **trader** running (healthy) · up 10h 34m · restarts 0 · CPU 0.5% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ c691b48 (code 4ad3e89) · behind main 0 (as of the last fetch) · 20 changed tracked file(s)
- last fetch 10-21 00:19 UTC (0m ago) · HEAD last moved 10-21 00:09 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-21 00:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 00:20 UTC (0m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-21 00:07 UTC (12m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 00:19 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader e993b963c104 · Lab e993b963c104 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 00:18 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T00:20:05+00:00","checkout":{"behind":0,"branch":"main","changed":20,"code_commit":"4ad3e89","commit":"c691b48","head_moved":"2026-10-21T00:09:02+00:00","last_fetch":"2026-10-21T00:19:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":144.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":36559},{"commit":null,"cpu_pct":4.57,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":201282},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":110.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":36537},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":201282},{"commit":null,"cpu_pct":5.7,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":445.4,"restarts":0,"service":"harvester","state":"running","uptime_s":7073},{"commit":null,"cpu_pct":1.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":36558},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":36538},{"commit":null,"cpu_pct":109.89,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":912.3,"restarts":3,"service":"research","state":"running","uptime_s":36512},{"commit":"a21d6984b525","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.3,"restarts":0,"service":"trader","state":"running","uptime_s":38066}],"cron":{"lab_ops":{"at":"2026-10-21T00:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T00:20:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-21T00:07:06+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T00:18:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e993b963c104","bundle_pending":null,"lab_bundle":"e993b963c104","last_ok":"2026-10-21T00:19:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
