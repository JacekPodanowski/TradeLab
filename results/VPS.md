# VPS · 2026-10-21 04:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 8m · restarts 3 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 12h · restarts 0 · CPU 9.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 11m · restarts 16 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 12h · restarts 0 · CPU 0.1% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 11m · restarts 0 · CPU 105.9% · mem 463 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 2h 11m · restarts 3 · CPU 1.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 12m · restarts 4 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 2h 10m · restarts 4 · CPU 123.9% · mem 1944 MiB of 5632 MiB (35%)
- **trader** running (healthy) · up 14h 48m · restarts 0 · CPU 1.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 7b180ec (code d1b79a5) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-21 04:33 UTC (0m ago) · HEAD last moved 10-21 04:27 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 04:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 04:30 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-21 04:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 04:33 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader d06ec6c2f174 · Lab d06ec6c2f174 · the same

## Research
- ON (default: default on) · queue 30 task(s), about 0.0 h · status 10-21 04:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T04:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"d1b79a5","commit":"7b180ec","head_moved":"2026-10-21T04:27:51+00:00","last_fetch":"2026-10-21T04:33:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":7692},{"commit":null,"cpu_pct":8.97,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":216519},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":16,"service":"dashboard","state":"running","uptime_s":7887},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":216519},{"commit":null,"cpu_pct":105.87,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":462.7,"restarts":0,"service":"harvester","state":"running","uptime_s":22310},{"commit":null,"cpu_pct":1.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":7904},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":7944},{"commit":null,"cpu_pct":123.9,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1943.6,"restarts":4,"service":"research","state":"running","uptime_s":7842},{"commit":"a21d6984b525","cpu_pct":1.74,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":53303}],"cron":{"lab_ops":{"at":"2026-10-21T04:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T04:30:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-21T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":30,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T04:33:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d06ec6c2f174","bundle_pending":null,"lab_bundle":"d06ec6c2f174","last_ok":"2026-10-21T04:33:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
