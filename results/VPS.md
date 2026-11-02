# VPS · 2026-11-02 00:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 18m · restarts 2 · CPU 0.0% · mem 177 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 7h · restarts 0 · CPU 4.4% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 19m · restarts 53 · CPU 0.5% · mem 74 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 7h · restarts 0 · CPU 177.5% · mem 61 MiB of 128 MiB (48%)
- **harvester** running · up 7h 6m · restarts 20 · CPU 30.4% · mem 400 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 7h 19m · restarts 2 · CPU 0.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 7h 19m · restarts 2 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 7h 18m · restarts 2 · CPU 0.2% · mem 484 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 7h 39m · restarts 0 · CPU 151.7% · mem 179 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.7 of 95.8 GB used

## Checkout
- main @ 7032c7c (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 23:59 UTC (0m ago) · HEAD last moved 11-01 23:47 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 23:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 00:00 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 11-01 23:07 UTC (52m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 23:59 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 23:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T00:00:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"7032c7c","head_moved":"2026-11-01T23:47:47+00:00","last_fetch":"2026-11-01T23:59:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":177.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":26338},{"commit":null,"cpu_pct":4.42,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1236881},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":26357},{"commit":null,"cpu_pct":177.47,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":60.8,"restarts":0,"service":"db","state":"running","uptime_s":1236881},{"commit":null,"cpu_pct":30.4,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":400.4,"restarts":20,"service":"harvester","state":"running","uptime_s":25598},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":26390},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":26354},{"commit":null,"cpu_pct":0.16,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":483.7,"restarts":2,"service":"research","state":"running","uptime_s":26326},{"commit":"efc9857b8379","cpu_pct":151.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":179.3,"restarts":0,"service":"trader","state":"running","uptime_s":27547}],"cron":{"lab_ops":{"at":"2026-11-01T23:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T00:00:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-11-01T23:07:07+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T23:59:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T23:59:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
