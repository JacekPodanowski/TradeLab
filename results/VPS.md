# VPS · 2026-11-30 21:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 39m · restarts 0 · CPU 0.0% · mem 203 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 43d 5h · restarts 0 · CPU 3.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 29d 5h · restarts 53 · CPU 0.3% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 43d 5h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 20d 3h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 23h 39m · restarts 0 · CPU 0.3% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 23h 39m · restarts 0 · CPU 0.0% · mem 166 MiB of 576 MiB (29%)
- **research** running · up 23h 39m · restarts 0 · CPU 0.0% · mem 1428 MiB of 4096 MiB (35%)
- **trader** running (healthy) · up 23h 39m · restarts 0 · CPU 4.5% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.4 of 95.8 GB used

## Checkout
- main @ 9e751ae (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-30 21:54 UTC (0m ago) · HEAD last moved 11-30 21:41 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 21:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-30 21:55 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 11-30 21:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 21:54 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 21:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T21:55:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"9e751ae","head_moved":"2026-11-30T21:41:36+00:00","last_fetch":"2026-11-30T21:54:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":203.2,"restarts":0,"service":"analyzer","state":"running","uptime_s":85181},{"commit":null,"cpu_pct":3.81,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3734981},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":2524456},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.5,"restarts":0,"service":"db","state":"running","uptime_s":3734981},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1741040},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.6,"restarts":0,"service":"lab-api","state":"running","uptime_s":85181},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":165.7,"restarts":0,"service":"lab-sync","state":"running","uptime_s":85181},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1427.5,"restarts":0,"service":"research","state":"running","uptime_s":85181},{"commit":"efc9857b8379","cpu_pct":4.47,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.7,"restarts":0,"service":"trader","state":"running","uptime_s":85181}],"cron":{"lab_ops":{"at":"2026-11-30T21:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-30T21:55:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-11-30T21:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T21:54:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T21:54:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
