# VPS · 2026-10-30 01:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 168 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 8h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 1d 3h · restarts 50 · CPU 0.3% · mem 59 MiB of 256 MiB (23%)
- **db** running (healthy) · up 11d 8h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 1h 33m · restarts 11 · CPU 12.8% · mem 456 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 3h · restarts 15 · CPU 0.5% · mem 53 MiB of 192 MiB (28%)
- **lab-sync** running · up 1d 3h · restarts 15 · CPU 0.0% · mem 175 MiB of 320 MiB (55%)
- **research** running · up 1d 3h · restarts 15 · CPU 0.0% · mem 765 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 10.2% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.9 of 95.8 GB used

## Checkout
- main @ 76821f0 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-30 01:15 UTC (0m ago) · HEAD last moved 10-30 01:10 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 01:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 01:15 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-30 01:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 01:15 UTC (0m ago)) · broker connected · 24 position(s), 0 order(s)
- bundle: Trader 09861fa2346a · Lab 09861fa2346a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 01:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T01:16:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"76821f0","head_moved":"2026-10-30T01:10:19+00:00","last_fetch":"2026-10-30T01:15:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":168.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":97070},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":982238},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":97246},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.4,"restarts":0,"service":"db","state":"running","uptime_s":982238},{"commit":null,"cpu_pct":12.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":456.3,"restarts":11,"service":"harvester","state":"running","uptime_s":5588},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":52.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":97285},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":175.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":97299},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":764.6,"restarts":15,"service":"research","state":"running","uptime_s":97245},{"commit":"efc9857b8379","cpu_pct":10.17,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.6,"restarts":0,"service":"trader","state":"running","uptime_s":301704}],"cron":{"lab_ops":{"at":"2026-10-30T01:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T01:15:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-30T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T01:16:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"09861fa2346a","bundle_pending":null,"lab_bundle":"09861fa2346a","last_ok":"2026-10-30T01:15:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":24,"role":"primary"}}
```
