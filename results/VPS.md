# VPS · 2026-10-21 02:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 56m · restarts 2 · CPU 0.0% · mem 144 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 11h 55m · restarts 15 · CPU 0.3% · mem 111 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 44m · restarts 0 · CPU 88.8% · mem 504 MiB of 1024 MiB (49%)
- **lab-api** running (healthy) · up 11h 56m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 11h 55m · restarts 3 · CPU 0.0% · mem 121 MiB of 256 MiB (47%)
- **research** running · up 11h 55m · restarts 3 · CPU 0.0% · mem 705 MiB of 5632 MiB (13%)
- **trader** running (healthy) · up 12h 21m · restarts 0 · CPU 1.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.5 of 95.8 GB used

## Checkout
- main @ 8bfb1ba (code 4ad3e89) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 02:06 UTC (0m ago) · HEAD last moved 10-21 01:59 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-21 02:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 02:05 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-21 02:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 02:06 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader d7dbd6442618 · Lab d7dbd6442618 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 02:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T02:07:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"4ad3e89","commit":"8bfb1ba","head_moved":"2026-10-21T01:59:25+00:00","last_fetch":"2026-10-21T02:06:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":144.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":42978},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":207700},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":111.0,"restarts":15,"service":"dashboard","state":"running","uptime_s":42956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":207700},{"commit":null,"cpu_pct":88.76,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":503.9,"restarts":0,"service":"harvester","state":"running","uptime_s":13491},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":42976},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.4,"restarts":3,"service":"lab-sync","state":"running","uptime_s":42956},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":704.7,"restarts":3,"service":"research","state":"running","uptime_s":42931},{"commit":"a21d6984b525","cpu_pct":1.47,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":44484}],"cron":{"lab_ops":{"at":"2026-10-21T02:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T02:05:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-21T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T02:07:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d7dbd6442618","bundle_pending":null,"lab_bundle":"d7dbd6442618","last_ok":"2026-10-21T02:06:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
