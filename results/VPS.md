# VPS · 2026-10-20 15:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 53m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 22h · restarts 0 · CPU 3.8% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 52m · restarts 15 · CPU 0.4% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 1d 22h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 53m · restarts 0 · CPU 50.8% · mem 538 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 53m · restarts 2 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 52m · restarts 3 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 52m · restarts 3 · CPU 102.4% · mem 197 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1h 18m · restarts 0 · CPU 0.7% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ ec3f755 (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 15:03 UTC (0m ago) · HEAD last moved 10-20 14:58 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 15:03 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-20 15:00 UTC (3m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-20 14:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 15:03 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 15:02 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T15:04:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"ec3f755","head_moved":"2026-10-20T14:58:09+00:00","last_fetch":"2026-10-20T15:03:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":3196},{"commit":null,"cpu_pct":3.78,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":167918},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.8,"restarts":15,"service":"dashboard","state":"running","uptime_s":3174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.3,"restarts":0,"service":"db","state":"running","uptime_s":167918},{"commit":null,"cpu_pct":50.83,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":537.5,"restarts":0,"service":"harvester","state":"running","uptime_s":3194},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":3195},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":3175},{"commit":null,"cpu_pct":102.39,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":196.7,"restarts":3,"service":"research","state":"running","uptime_s":3149},{"commit":"a21d6984b525","cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.6,"restarts":0,"service":"trader","state":"running","uptime_s":4703}],"cron":{"lab_ops":{"at":"2026-10-20T15:03:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-20T15:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-20T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T15:02:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T15:03:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
