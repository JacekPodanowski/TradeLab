# VPS · 2026-10-19 17:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22m · restarts 3 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 22m · restarts 8 · CPU 1.0% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 1d 1h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 16h 1m · restarts 10 · CPU 167.1% · mem 522 MiB of 1024 MiB (51%)
- **lab-api** running (healthy) · up 23m · restarts 3 · CPU 0.6% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 23m · restarts 3 · CPU 0.3% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 22m · restarts 3 · CPU 0.0% · mem 169 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 5h 27m · restarts 0 · CPU 1.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 6dc6af7 (code a13e58e) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 17:37 UTC (0m ago) · HEAD last moved 10-19 17:30 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-19 17:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 17:35 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-19 17:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 17:37 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 8b6802273a13 · Lab 8b6802273a13 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 17:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T17:38:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a13e58e","commit":"6dc6af7","head_moved":"2026-10-19T17:30:26+00:00","last_fetch":"2026-10-19T17:37:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.9,"restarts":3,"service":"analyzer","state":"running","uptime_s":1335},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":90758},{"commit":null,"cpu_pct":1.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.9,"restarts":8,"service":"dashboard","state":"running","uptime_s":1366},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.2,"restarts":0,"service":"db","state":"running","uptime_s":90758},{"commit":null,"cpu_pct":167.12,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":522.0,"restarts":10,"service":"harvester","state":"running","uptime_s":57698},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":3,"service":"lab-api","state":"running","uptime_s":1388},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.3,"restarts":3,"service":"lab-sync","state":"running","uptime_s":1417},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":168.6,"restarts":3,"service":"research","state":"running","uptime_s":1372},{"commit":"a21d6984b525","cpu_pct":1.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.7,"restarts":0,"service":"trader","state":"running","uptime_s":19645}],"cron":{"lab_ops":{"at":"2026-10-19T17:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T17:35:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-19T17:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T17:37:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8b6802273a13","bundle_pending":null,"lab_bundle":"8b6802273a13","last_ok":"2026-10-19T17:37:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
