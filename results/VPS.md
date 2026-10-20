# VPS · 2026-10-20 15:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 25m · restarts 15 · CPU 1.2% · mem 114 MiB of 256 MiB (45%)
- **db** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 1h 26m · restarts 0 · CPU 121.9% · mem 510 MiB of 1024 MiB (50%)
- **lab-api** running (healthy) · up 1h 26m · restarts 2 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 25m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 25m · restarts 3 · CPU 0.0% · mem 227 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1h 51m · restarts 0 · CPU 0.8% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ d653bdd (code 4ad3e89) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-20 15:36 UTC (0m ago) · HEAD last moved 10-20 15:29 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 15:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 15:35 UTC (2m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-20 15:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 15:36 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader d798450106bd · Lab d798450106bd · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 15:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T15:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"4ad3e89","commit":"d653bdd","head_moved":"2026-10-20T15:29:45+00:00","last_fetch":"2026-10-20T15:36:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":5178},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":169900},{"commit":null,"cpu_pct":1.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":114.2,"restarts":15,"service":"dashboard","state":"running","uptime_s":5156},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.7,"restarts":0,"service":"db","state":"running","uptime_s":169900},{"commit":null,"cpu_pct":121.89,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":510.5,"restarts":0,"service":"harvester","state":"running","uptime_s":5175},{"commit":null,"cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":5176},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":5156},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":227.3,"restarts":3,"service":"research","state":"running","uptime_s":5131},{"commit":"a21d6984b525","cpu_pct":0.75,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.3,"restarts":0,"service":"trader","state":"running","uptime_s":6684}],"cron":{"lab_ops":{"at":"2026-10-20T15:36:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T15:35:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-20T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T15:36:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d798450106bd","bundle_pending":null,"lab_bundle":"d798450106bd","last_ok":"2026-10-20T15:36:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
