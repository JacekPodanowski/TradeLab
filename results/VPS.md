# VPS · 2026-12-01 20:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 22h · restarts 0 · CPU 0.0% · mem 214 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 44d 3h · restarts 0 · CPU 5.9% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 30d 3h · restarts 53 · CPU 2.4% · mem 17 MiB of 320 MiB (5%)
- **db** running (healthy) · up 44d 3h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 21d 1h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 1d 22h · restarts 0 · CPU 0.5% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 22h · restarts 0 · CPU 0.0% · mem 164 MiB of 576 MiB (29%)
- **research** running · up 1d 22h · restarts 0 · CPU 110.4% · mem 1228 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 1d 22h · restarts 0 · CPU 3.4% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 54.4 of 95.8 GB used

## Checkout
- main @ ce1b5fc (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 12-01 20:16 UTC (0m ago) · HEAD last moved 12-01 20:04 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-01 20:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-01 20:15 UTC (2m ago), exit 0, 3.2 s
- trader_autodeploy: last 12-01 20:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-01 20:16 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-01 20:16 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-12-01T20:17:13+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"ce1b5fc","head_moved":"2026-12-01T20:04:56+00:00","last_fetch":"2026-12-01T20:16:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":214.4,"restarts":0,"service":"analyzer","state":"running","uptime_s":165710},{"commit":null,"cpu_pct":5.9,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":3815510},{"commit":null,"cpu_pct":2.4,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":2604985},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.8,"restarts":0,"service":"db","state":"running","uptime_s":3815510},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1821569},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":165710},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":164.5,"restarts":0,"service":"lab-sync","state":"running","uptime_s":165710},{"commit":null,"cpu_pct":110.44,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1227.8,"restarts":0,"service":"research","state":"running","uptime_s":165710},{"commit":"efc9857b8379","cpu_pct":3.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.9,"restarts":0,"service":"trader","state":"running","uptime_s":165710}],"cron":{"lab_ops":{"at":"2026-12-01T20:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-01T20:15:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-12-01T20:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":54.4},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-01T20:16:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-01T20:16:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
