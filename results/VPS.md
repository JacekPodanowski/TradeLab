# VPS · 2026-10-22 03:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 11m · restarts 9 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 13m · restarts 22 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 11h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 24m · restarts 7 · CPU 2.7% · mem 409 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 1h 13m · restarts 9 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 13m · restarts 10 · CPU 101.6% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 1h 12m · restarts 10 · CPU 102.2% · mem 962 MiB of 5632 MiB (17%)
- **trader** running (healthy) · up 1d 13h · restarts 0 · CPU 0.8% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 5565c20 (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 03:26 UTC (1m ago) · HEAD last moved 10-22 03:16 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 03:26 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-22 03:25 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-22 03:07 UTC (19m ago), exit 0, 4.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 03:27 UTC (-1m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 03:25 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T03:27:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"5565c20","head_moved":"2026-10-22T03:16:37+00:00","last_fetch":"2026-10-22T03:26:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":4274},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":298899},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":22,"service":"dashboard","state":"running","uptime_s":4391},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":298899},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":409.0,"restarts":7,"service":"harvester","state":"running","uptime_s":1443},{"commit":null,"cpu_pct":0.17,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":4403},{"commit":null,"cpu_pct":101.59,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.8,"restarts":10,"service":"lab-sync","state":"running","uptime_s":4413},{"commit":null,"cpu_pct":102.18,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":962.1,"restarts":10,"service":"research","state":"running","uptime_s":4362},{"commit":"a21d6984b525","cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.5,"restarts":0,"service":"trader","state":"running","uptime_s":135683}],"cron":{"lab_ops":{"at":"2026-10-22T03:26:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-22T03:25:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-22T03:07:05+00:00","exit":0,"seconds":4.6}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T03:25:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T03:27:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
