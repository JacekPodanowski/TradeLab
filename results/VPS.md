# VPS · 2026-11-01 20:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 39m · restarts 2 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 39m · restarts 53 · CPU 1.7% · mem 74 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 3h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 3h 26m · restarts 20 · CPU 20.7% · mem 396 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 3h 39m · restarts 2 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 3h 39m · restarts 2 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 3h 38m · restarts 2 · CPU 0.0% · mem 470 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 3h 59m · restarts 0 · CPU 1.6% · mem 181 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.9 of 95.8 GB used

## Checkout
- main @ 5052e99 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 20:19 UTC (0m ago) · HEAD last moved 11-01 20:06 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 20:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 20:20 UTC (0m ago), exit 0, 6.1 s
- trader_autodeploy: last 11-01 20:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 20:19 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 20:18 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T20:20:08+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"5052e99","head_moved":"2026-11-01T20:06:44+00:00","last_fetch":"2026-11-01T20:19:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":13141},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1223685},{"commit":null,"cpu_pct":1.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":13160},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.8,"restarts":0,"service":"db","state":"running","uptime_s":1223685},{"commit":null,"cpu_pct":20.73,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":395.6,"restarts":20,"service":"harvester","state":"running","uptime_s":12402},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":13194},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":13158},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":470.5,"restarts":2,"service":"research","state":"running","uptime_s":13129},{"commit":"efc9857b8379","cpu_pct":1.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":180.6,"restarts":0,"service":"trader","state":"running","uptime_s":14351}],"cron":{"lab_ops":{"at":"2026-11-01T20:19:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T20:20:08+00:00","exit":0,"seconds":6.1},"trader_autodeploy":{"at":"2026-11-01T20:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T20:18:11+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T20:19:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
