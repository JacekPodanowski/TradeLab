# VPS · 2026-10-16 00:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 23m · restarts 7 · CPU 0.0% · mem 559 MiB of 1536 MiB (36%)
- **autoheal** running (healthy) · up 5d 4h · restarts 0 · CPU 3.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 4h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 45m · restarts 1 · CPU 4.9% · mem 558 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 10h 23m · restarts 7 · CPU 0.2% · mem 24 MiB of 256 MiB (9%)
- **lab-sync** running · up 10h 23m · restarts 7 · CPU 0.0% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 10h 22m · restarts 7 · CPU 0.0% · mem 423 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 12h 51m · restarts 0 · CPU 0.6% · mem 53 MiB of 256 MiB (21%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 29bd280 (code 04bd815) · behind main 0 (as of the last fetch) · 37 changed tracked file(s)
- last fetch 10-16 00:09 UTC (0m ago) · HEAD last moved 10-16 00:02 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-16 00:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 00:10 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-16 00:07 UTC (2m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 00:09 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader e038035cc687 · Lab e038035cc687 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 00:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T00:10:04+00:00","checkout":{"behind":0,"branch":"main","changed":37,"code_commit":"04bd815","commit":"29bd280","head_moved":"2026-10-16T00:02:31+00:00","last_fetch":"2026-10-16T00:09:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":559.3,"restarts":7,"service":"analyzer","state":"running","uptime_s":37397},{"commit":null,"cpu_pct":2.99,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":449533},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.6,"restarts":0,"service":"db","state":"running","uptime_s":363520},{"commit":null,"cpu_pct":4.89,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":558.1,"restarts":1,"service":"harvester","state":"running","uptime_s":2748},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":24.2,"restarts":7,"service":"lab-api","state":"running","uptime_s":37396},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.4,"restarts":7,"service":"lab-sync","state":"running","uptime_s":37400},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":422.6,"restarts":7,"service":"research","state":"running","uptime_s":37340},{"commit":"a21d6984b525","cpu_pct":0.62,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":52.6,"restarts":0,"service":"trader","state":"running","uptime_s":46314}],"cron":{"lab_ops":{"at":"2026-10-16T00:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T00:10:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-16T00:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T00:10:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e038035cc687","bundle_pending":null,"lab_bundle":"e038035cc687","last_ok":"2026-10-16T00:09:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
