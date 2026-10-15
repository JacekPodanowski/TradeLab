# VPS · 2026-10-15 21:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 8m · restarts 7 · CPU 0.0% · mem 490 MiB of 1536 MiB (32%)
- **autoheal** running (healthy) · up 5d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 2h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 29m · restarts 5 · CPU 5.4% · mem 393 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 8h 8m · restarts 7 · CPU 5.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8h 8m · restarts 7 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 8h 7m · restarts 7 · CPU 0.0% · mem 388 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 10h 36m · restarts 0 · CPU 2.2% · mem 96 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 306ad8f (code 04bd815) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 21:55 UTC (0m ago) · HEAD last moved 10-15 21:40 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 21:54 UTC (0m ago), exit 0, 1.6 s
- lab_watchdog: last 10-15 21:55 UTC (-1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-15 21:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 21:54 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 21:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T21:55:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"04bd815","commit":"306ad8f","head_moved":"2026-10-15T21:40:24+00:00","last_fetch":"2026-10-15T21:55:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":490.0,"restarts":7,"service":"analyzer","state":"running","uptime_s":29295},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":441431},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.8,"restarts":0,"service":"db","state":"running","uptime_s":355418},{"commit":null,"cpu_pct":5.43,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.7,"restarts":5,"service":"harvester","state":"running","uptime_s":5383},{"commit":null,"cpu_pct":5.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":29294},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.9,"restarts":7,"service":"lab-sync","state":"running","uptime_s":29298},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":387.5,"restarts":7,"service":"research","state":"running","uptime_s":29238},{"commit":"a21d6984b525","cpu_pct":2.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.4,"restarts":0,"service":"trader","state":"running","uptime_s":38212}],"cron":{"lab_ops":{"at":"2026-10-15T21:54:03+00:00","exit":0,"seconds":1.6},"lab_watchdog":{"at":"2026-10-15T21:55:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-15T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T21:54:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T21:54:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
