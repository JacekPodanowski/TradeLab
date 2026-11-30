# VPS · 2026-11-30 05:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 32m · restarts 0 · CPU 0.0% · mem 198 MiB of 3072 MiB (6%)
- **autoheal** running (healthy) · up 42d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 28d 13h · restarts 53 · CPU 0.3% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 42d 13h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 19d 11h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 7h 32m · restarts 0 · CPU 0.2% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 7h 32m · restarts 0 · CPU 0.0% · mem 148 MiB of 576 MiB (26%)
- **research** running · up 7h 32m · restarts 0 · CPU 105.4% · mem 777 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 7h 32m · restarts 0 · CPU 3.0% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.3 of 95.8 GB used

## Checkout
- main @ a3f6efb (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-30 05:47 UTC (0m ago) · HEAD last moved 11-30 05:36 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 05:47 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-30 05:45 UTC (3m ago), exit 0, 0.9 s
- trader_autodeploy: last 11-30 05:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 05:47 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 05:47 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T05:48:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"a3f6efb","head_moved":"2026-11-30T05:36:38+00:00","last_fetch":"2026-11-30T05:47:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":198.2,"restarts":0,"service":"analyzer","state":"running","uptime_s":27161},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3676960},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":2466436},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.0,"restarts":0,"service":"db","state":"running","uptime_s":3676960},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1683020},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.6,"restarts":0,"service":"lab-api","state":"running","uptime_s":27161},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":148.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":27161},{"commit":null,"cpu_pct":105.42,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":777.0,"restarts":0,"service":"research","state":"running","uptime_s":27161},{"commit":"efc9857b8379","cpu_pct":2.96,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.0,"restarts":0,"service":"trader","state":"running","uptime_s":27161}],"cron":{"lab_ops":{"at":"2026-11-30T05:47:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-30T05:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-11-30T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T05:47:15+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T05:47:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
