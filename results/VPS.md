# VPS · 2026-10-21 01:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 45m · restarts 2 · CPU 0.0% · mem 144 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 11h 44m · restarts 15 · CPU 14.5% · mem 111 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 33m · restarts 0 · CPU 122.8% · mem 484 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 11h 45m · restarts 2 · CPU 1.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 11h 44m · restarts 3 · CPU 0.0% · mem 121 MiB of 256 MiB (47%)
- **research** running · up 11h 44m · restarts 3 · CPU 0.0% · mem 701 MiB of 5632 MiB (12%)
- **trader** running (healthy) · up 12h 10m · restarts 0 · CPU 0.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.5 of 95.8 GB used

## Checkout
- main @ 5740891 (code 4ad3e89) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-21 01:55 UTC (0m ago) · HEAD last moved 10-21 01:43 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-21 01:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 01:55 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-21 01:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 01:55 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader d7dbd6442618 · Lab d7dbd6442618 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 01:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T01:56:04+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"4ad3e89","commit":"5740891","head_moved":"2026-10-21T01:43:40+00:00","last_fetch":"2026-10-21T01:55:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":144.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":42318},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":207040},{"commit":null,"cpu_pct":14.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":111.0,"restarts":15,"service":"dashboard","state":"running","uptime_s":42296},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":207040},{"commit":null,"cpu_pct":122.83,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":484.5,"restarts":0,"service":"harvester","state":"running","uptime_s":12831},{"commit":null,"cpu_pct":1.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":42317},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":42297},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":700.6,"restarts":3,"service":"research","state":"running","uptime_s":42271},{"commit":"a21d6984b525","cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":43825}],"cron":{"lab_ops":{"at":"2026-10-21T01:55:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T01:55:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-21T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T01:55:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d7dbd6442618","bundle_pending":null,"lab_bundle":"d7dbd6442618","last_ok":"2026-10-21T01:55:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
