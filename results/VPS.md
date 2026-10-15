# VPS · 2026-10-15 22:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 47m · restarts 7 · CPU 0.0% · mem 538 MiB of 1536 MiB (35%)
- **autoheal** running (healthy) · up 5d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 3h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 9m · restarts 0 · CPU 2.1% · mem 419 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 8h 47m · restarts 7 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8h 47m · restarts 7 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 8h 46m · restarts 7 · CPU 0.0% · mem 387 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 11h 15m · restarts 0 · CPU 0.3% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ bfe7fc1 (code 04bd815) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 22:33 UTC (0m ago) · HEAD last moved 10-15 22:33 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 22:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 22:30 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-15 22:07 UTC (27m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 22:33 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 22:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T22:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"04bd815","commit":"bfe7fc1","head_moved":"2026-10-15T22:33:10+00:00","last_fetch":"2026-10-15T22:33:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":538.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":31636},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":443772},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.8,"restarts":0,"service":"db","state":"running","uptime_s":357759},{"commit":null,"cpu_pct":2.14,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":419.1,"restarts":0,"service":"harvester","state":"running","uptime_s":589},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":31635},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.6,"restarts":7,"service":"lab-sync","state":"running","uptime_s":31639},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":387.4,"restarts":7,"service":"research","state":"running","uptime_s":31578},{"commit":"a21d6984b525","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.6,"restarts":0,"service":"trader","state":"running","uptime_s":40553}],"cron":{"lab_ops":{"at":"2026-10-15T22:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T22:30:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-15T22:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T22:33:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T22:33:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
