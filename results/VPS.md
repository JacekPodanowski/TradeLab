# VPS · 2026-10-21 18:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 20 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 1h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1h 56m · restarts 3 · CPU 2.9% · mem 383 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 10m · restarts 7 · CPU 0.7% · mem 65 MiB of 256 MiB (26%)
- **lab-sync** running · up 10m · restarts 8 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 10m · restarts 8 · CPU 0.0% · mem 169 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 4h · restarts 0 · CPU 0.4% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 76cf5a5 (code f3af8ea) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-21 18:19 UTC (0m ago) · HEAD last moved 10-21 18:09 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer f3af8ea · dashboard f3af8ea · lab-api f3af8ea · lab-sync f3af8ea · research f3af8ea · trader a21d698 · main's code f3af8ea

## Cron
- lab_ops: last 10-21 18:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 18:20 UTC (0m ago), exit 0, 3.8 s
- trader_autodeploy: last 10-21 18:07 UTC (12m ago), exit 0, 4.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 18:19 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 18:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T18:20:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"f3af8ea","commit":"76cf5a5","head_moved":"2026-10-21T18:09:15+00:00","last_fetch":"2026-10-21T18:19:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"f3af8ea","dashboard":"f3af8ea","lab-api":"f3af8ea","lab-sync":"f3af8ea","research":"f3af8ea","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":557},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":266082},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":20,"service":"dashboard","state":"running","uptime_s":630},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":266082},{"commit":null,"cpu_pct":2.91,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":383.1,"restarts":3,"service":"harvester","state":"running","uptime_s":6997},{"commit":null,"cpu_pct":0.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":7,"service":"lab-api","state":"running","uptime_s":648},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.3,"restarts":8,"service":"lab-sync","state":"running","uptime_s":657},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":169.0,"restarts":8,"service":"research","state":"running","uptime_s":609},{"commit":"a21d6984b525","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.5,"restarts":0,"service":"trader","state":"running","uptime_s":102866}],"cron":{"lab_ops":{"at":"2026-10-21T18:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T18:20:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-10-21T18:07:06+00:00","exit":0,"seconds":4.1}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T18:19:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T18:19:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
