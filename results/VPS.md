# VPS · 2026-10-20 15:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 48m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 47m · restarts 15 · CPU 0.7% · mem 114 MiB of 256 MiB (45%)
- **db** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 1h 48m · restarts 0 · CPU 103.3% · mem 560 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 1h 48m · restarts 2 · CPU 4.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 47m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 47m · restarts 3 · CPU 0.0% · mem 237 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 2h 13m · restarts 0 · CPU 0.9% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 0f7d7b3 (code 4ad3e89) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-20 15:58 UTC (0m ago) · HEAD last moved 10-20 15:45 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 15:58 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-20 15:55 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-20 15:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 15:58 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader d5ff814f073a · Lab d5ff814f073a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 15:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T15:59:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"4ad3e89","commit":"0f7d7b3","head_moved":"2026-10-20T15:45:42+00:00","last_fetch":"2026-10-20T15:58:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":6498},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":171220},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":114.2,"restarts":15,"service":"dashboard","state":"running","uptime_s":6475},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.4,"restarts":0,"service":"db","state":"running","uptime_s":171220},{"commit":null,"cpu_pct":103.34,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":559.5,"restarts":0,"service":"harvester","state":"running","uptime_s":6495},{"commit":null,"cpu_pct":4.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":6496},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":6476},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":237.1,"restarts":3,"service":"research","state":"running","uptime_s":6451},{"commit":"a21d6984b525","cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.4,"restarts":0,"service":"trader","state":"running","uptime_s":8004}],"cron":{"lab_ops":{"at":"2026-10-20T15:58:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-20T15:55:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-20T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T15:59:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d5ff814f073a","bundle_pending":null,"lab_bundle":"d5ff814f073a","last_ok":"2026-10-20T15:58:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
