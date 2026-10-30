# VPS · 2026-10-30 03:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 40 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 11d 10h · restarts 0 · CPU 4.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 4h · restarts 50 · CPU 0.4% · mem 37 MiB of 256 MiB (14%)
- **db** running (healthy) · up 11d 10h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 1h 45m · restarts 12 · CPU 4.3% · mem 502 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 1d 4h · restarts 15 · CPU 0.2% · mem 38 MiB of 192 MiB (20%)
- **lab-sync** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 185 MiB of 320 MiB (58%)
- **research** running · up 1d 4h · restarts 15 · CPU 333.4% · mem 2240 MiB of 4096 MiB (55%)
- **trader** running (healthy) · up 3d 13h · restarts 0 · CPU 17.2% · mem 190 MiB of 512 MiB (37%)

## Disk
- data/: 6.46 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.7 of 95.8 GB used

## Checkout
- main @ bc87dcb (code 8e000b2) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-30 03:05 UTC (0m ago) · HEAD last moved 10-30 03:00 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 03:05 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 03:05 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-30 02:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 03:05 UTC (0m ago)) · broker connected · 18 position(s), 0 order(s)
- bundle: Trader a76a6948ae1e · Lab a76a6948ae1e · the same

## Research
- ON (default: default on) · queue 88 task(s), about 0.0 h · status 10-30 03:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T03:06:01+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"8e000b2","commit":"bc87dcb","head_moved":"2026-10-30T03:00:30+00:00","last_fetch":"2026-10-30T03:05:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":40.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":103670},{"commit":null,"cpu_pct":4.12,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":988838},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":36.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":103847},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.5,"restarts":0,"service":"db","state":"running","uptime_s":988838},{"commit":null,"cpu_pct":4.3,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":502.1,"restarts":12,"service":"harvester","state":"running","uptime_s":6322},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":38.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":103885},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":184.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":103900},{"commit":null,"cpu_pct":333.43,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2239.5,"restarts":15,"service":"research","state":"running","uptime_s":103846},{"commit":"efc9857b8379","cpu_pct":17.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.3,"restarts":0,"service":"trader","state":"running","uptime_s":308304}],"cron":{"lab_ops":{"at":"2026-10-30T03:05:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T03:05:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-30T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.46,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":88,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T03:05:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a76a6948ae1e","bundle_pending":null,"lab_bundle":"a76a6948ae1e","last_ok":"2026-10-30T03:05:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":18,"role":"primary"}}
```
