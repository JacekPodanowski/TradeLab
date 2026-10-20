# VPS · 2026-10-20 15:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 15m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 23h · restarts 0 · CPU 3.2% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 14m · restarts 15 · CPU 0.2% · mem 114 MiB of 256 MiB (45%)
- **db** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1h 15m · restarts 0 · CPU 62.5% · mem 545 MiB of 1024 MiB (53%)
- **lab-api** running (healthy) · up 1h 15m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 14m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 14m · restarts 3 · CPU 0.2% · mem 740 MiB of 5632 MiB (13%)
- **trader** running (healthy) · up 1h 40m · restarts 0 · CPU 14.0% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 7001e84 (code 4ad3e89) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-20 15:25 UTC (0m ago) · HEAD last moved 10-20 15:13 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 15:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 15:25 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-20 15:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 15:25 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 5233dfd5ac4e · Lab f9d6691c858f · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 15:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T15:26:02+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"4ad3e89","commit":"7001e84","head_moved":"2026-10-20T15:13:54+00:00","last_fetch":"2026-10-20T15:25:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":4516},{"commit":null,"cpu_pct":3.23,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":169238},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":114.2,"restarts":15,"service":"dashboard","state":"running","uptime_s":4494},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.4,"restarts":0,"service":"db","state":"running","uptime_s":169238},{"commit":null,"cpu_pct":62.49,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":544.7,"restarts":0,"service":"harvester","state":"running","uptime_s":4514},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":4515},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":4495},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":740.4,"restarts":3,"service":"research","state":"running","uptime_s":4469},{"commit":"a21d6984b525","cpu_pct":13.98,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.4,"restarts":0,"service":"trader","state":"running","uptime_s":6023}],"cron":{"lab_ops":{"at":"2026-10-20T15:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T15:25:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-20T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T15:26:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5233dfd5ac4e","bundle_pending":null,"lab_bundle":"f9d6691c858f","last_ok":"2026-10-20T15:25:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
