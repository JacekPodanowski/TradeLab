# VPS · 2026-10-13 04:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 25m · restarts 28 · CPU 0.0% · mem 355 MiB of 768 MiB (46%)
- **autoheal** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 5h 51m · restarts 5 · CPU 136.1% · mem 579 MiB of 1024 MiB (57%)
- **lab-api** running (healthy) · up 3h 28m · restarts 22 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 29m · restarts 28 · CPU 0.1% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 3h 28m · restarts 29 · CPU 104.0% · mem 1974 MiB of 5632 MiB (35%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.3% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 5841bb5 (code 3029cde) · behind main 0 (as of the last fetch) · 25 changed tracked file(s)
- last fetch 10-13 04:46 UTC (0m ago) · HEAD last moved 10-13 04:40 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 04:46 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 04:45 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-13 04:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 04:46 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader ee257081a834 · Lab ee257081a834 · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-13 04:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T04:47:02+00:00","checkout":{"behind":0,"branch":"main","changed":25,"code_commit":"3029cde","commit":"5841bb5","head_moved":"2026-10-13T04:40:31+00:00","last_fetch":"2026-10-13T04:46:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":354.8,"restarts":28,"service":"analyzer","state":"running","uptime_s":12347},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":206952},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.8,"restarts":0,"service":"db","state":"running","uptime_s":120938},{"commit":null,"cpu_pct":136.11,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":579.0,"restarts":5,"service":"harvester","state":"running","uptime_s":21069},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":12531},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.2,"restarts":28,"service":"lab-sync","state":"running","uptime_s":12556},{"commit":null,"cpu_pct":104.0,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1974.3,"restarts":29,"service":"research","state":"running","uptime_s":12514},{"commit":"1a80d4ccc6b8","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.2,"restarts":0,"service":"trader","state":"running","uptime_s":92326}],"cron":{"lab_ops":{"at":"2026-10-13T04:46:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T04:45:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-13T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T04:46:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ee257081a834","bundle_pending":null,"lab_bundle":"ee257081a834","last_ok":"2026-10-13T04:46:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
