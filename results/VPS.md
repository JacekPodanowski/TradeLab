# VPS · 2026-10-15 15:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 49m · restarts 7 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 20h · restarts 0 · CPU 7.2% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 20h · restarts 0 · CPU 0.0% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 1h 11m · restarts 2 · CPU 3.3% · mem 384 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 1h 49m · restarts 7 · CPU 47.9% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 49m · restarts 7 · CPU 0.0% · mem 96 MiB of 256 MiB (37%)
- **research** running · up 1h 48m · restarts 7 · CPU 0.0% · mem 394 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 4h 17m · restarts 0 · CPU 57.6% · mem 93 MiB of 256 MiB (36%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 609804f (code 04bd815) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-15 15:35 UTC (0m ago) · HEAD last moved 10-15 15:21 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 15:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 15:35 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-15 15:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 15:35 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 15:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T15:36:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"04bd815","commit":"609804f","head_moved":"2026-10-15T15:21:17+00:00","last_fetch":"2026-10-15T15:35:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":7,"service":"analyzer","state":"running","uptime_s":6557},{"commit":null,"cpu_pct":7.17,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":418694},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.3,"restarts":0,"service":"db","state":"running","uptime_s":332681},{"commit":null,"cpu_pct":3.26,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":384.2,"restarts":2,"service":"harvester","state":"running","uptime_s":4269},{"commit":null,"cpu_pct":47.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":6557},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":95.8,"restarts":7,"service":"lab-sync","state":"running","uptime_s":6561},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":394.5,"restarts":7,"service":"research","state":"running","uptime_s":6500},{"commit":"a21d6984b525","cpu_pct":57.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":93.0,"restarts":0,"service":"trader","state":"running","uptime_s":15475}],"cron":{"lab_ops":{"at":"2026-10-15T15:35:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T15:35:03+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-15T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T15:35:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T15:35:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
