# VPS · 2026-11-02 00:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 29m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 30m · restarts 53 · CPU 0.2% · mem 74 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 7h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 7h 17m · restarts 20 · CPU 3.5% · mem 403 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 7h 30m · restarts 2 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 7h 30m · restarts 2 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 7h 29m · restarts 2 · CPU 100.1% · mem 543 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 7h 50m · restarts 0 · CPU 3.7% · mem 182 MiB of 512 MiB (36%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.3 of 95.8 GB used

## Checkout
- main @ b9951e5 (code 5dc714a) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 11-02 00:10 UTC (0m ago) · HEAD last moved 11-02 00:03 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 00:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 00:10 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-02 00:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 00:10 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 00:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T00:11:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"5dc714a","commit":"b9951e5","head_moved":"2026-11-02T00:03:00+00:00","last_fetch":"2026-11-02T00:10:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.7,"restarts":2,"service":"analyzer","state":"running","uptime_s":26996},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1237539},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":27015},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.3,"restarts":0,"service":"db","state":"running","uptime_s":1237539},{"commit":null,"cpu_pct":3.48,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":402.9,"restarts":20,"service":"harvester","state":"running","uptime_s":26256},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":27048},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":27012},{"commit":null,"cpu_pct":100.1,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":542.9,"restarts":2,"service":"research","state":"running","uptime_s":26984},{"commit":"efc9857b8379","cpu_pct":3.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":182.0,"restarts":0,"service":"trader","state":"running","uptime_s":28205}],"cron":{"lab_ops":{"at":"2026-11-02T00:10:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T00:10:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-02T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T00:10:33+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T00:10:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
