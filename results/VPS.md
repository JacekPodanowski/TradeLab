# VPS · 2026-10-20 22:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 50m · restarts 2 · CPU 0.0% · mem 82 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 49m · restarts 15 · CPU 0.2% · mem 109 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 43m · restarts 2 · CPU 2.1% · mem 388 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 7h 50m · restarts 2 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **lab-sync** running · up 7h 49m · restarts 3 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 7h 49m · restarts 3 · CPU 0.0% · mem 460 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 8h 15m · restarts 0 · CPU 0.4% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 5b4537e (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 22:00 UTC (0m ago) · HEAD last moved 10-20 21:47 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 22:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 22:00 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-20 21:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 22:00 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 22:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T22:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"5b4537e","head_moved":"2026-10-20T21:47:54+00:00","last_fetch":"2026-10-20T22:00:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":82.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":28217},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":192939},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":108.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":28194},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":192939},{"commit":null,"cpu_pct":2.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.9,"restarts":2,"service":"harvester","state":"running","uptime_s":6221},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":28215},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":28195},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":459.7,"restarts":3,"service":"research","state":"running","uptime_s":28170},{"commit":"a21d6984b525","cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.9,"restarts":0,"service":"trader","state":"running","uptime_s":29723}],"cron":{"lab_ops":{"at":"2026-10-20T22:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T22:00:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-20T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T22:00:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T22:00:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
