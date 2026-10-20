# VPS · 2026-10-20 01:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 45m · restarts 3 · CPU 0.0% · mem 143 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 45m · restarts 8 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 23h 24m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 7h 46m · restarts 3 · CPU 2.1% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 46m · restarts 3 · CPU 106.1% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 7h 45m · restarts 3 · CPU 0.0% · mem 376 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 12h 50m · restarts 0 · CPU 1.3% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 8b44f94 (code a13e58e) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 01:00 UTC (1m ago) · HEAD last moved 10-20 00:50 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-20 01:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 01:00 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-20 00:07 UTC (53m ago), exit 0, 3.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 01:01 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 6870a50a77cb · Lab 6870a50a77cb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 00:59 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T01:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a13e58e","commit":"8b44f94","head_moved":"2026-10-20T00:50:39+00:00","last_fetch":"2026-10-20T01:00:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":142.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":27917},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":117340},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":8,"service":"dashboard","state":"running","uptime_s":27948},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":117340},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":84280},{"commit":null,"cpu_pct":2.13,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.0,"restarts":3,"service":"lab-api","state":"running","uptime_s":27970},{"commit":null,"cpu_pct":106.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":27999},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":376.5,"restarts":3,"service":"research","state":"running","uptime_s":27954},{"commit":"a21d6984b525","cpu_pct":1.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.8,"restarts":0,"service":"trader","state":"running","uptime_s":46227}],"cron":{"lab_ops":{"at":"2026-10-20T01:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T01:00:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-20T00:07:05+00:00","exit":0,"seconds":3.4}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T00:59:33+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6870a50a77cb","bundle_pending":null,"lab_bundle":"6870a50a77cb","last_ok":"2026-10-20T01:01:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
