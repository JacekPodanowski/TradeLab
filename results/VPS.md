# VPS · 2026-10-30 04:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 6h · restarts 15 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 6h · restarts 50 · CPU 0.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 12h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 3h 24m · restarts 12 · CPU 5.8% · mem 490 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 1d 6h · restarts 15 · CPU 0.4% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 6h · restarts 15 · CPU 0.0% · mem 195 MiB of 320 MiB (61%)
- **research** running · up 1d 6h · restarts 15 · CPU 0.1% · mem 1412 MiB of 4096 MiB (34%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 7.9% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.5 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.1 of 95.8 GB used

## Checkout
- main @ 1f52797 (code 8e000b2) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-30 04:44 UTC (0m ago) · HEAD last moved 10-30 04:35 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 04:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 04:45 UTC (-1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-30 04:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 04:44 UTC (0m ago)) · broker connected · 13 position(s), 0 order(s)
- bundle: Trader 2a5863271114 · Lab 2a5863271114 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 04:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T04:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"8e000b2","commit":"1f52797","head_moved":"2026-10-30T04:35:16+00:00","last_fetch":"2026-10-30T04:44:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":109611},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":994778},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":109787},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.9,"restarts":0,"service":"db","state":"running","uptime_s":994778},{"commit":null,"cpu_pct":5.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":490.2,"restarts":12,"service":"harvester","state":"running","uptime_s":12263},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":109826},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":195.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":109840},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1412.1,"restarts":15,"service":"research","state":"running","uptime_s":109786},{"commit":"efc9857b8379","cpu_pct":7.9,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.2,"restarts":0,"service":"trader","state":"running","uptime_s":314244}],"cron":{"lab_ops":{"at":"2026-10-30T04:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T04:45:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-30T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.5,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T04:44:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2a5863271114","bundle_pending":null,"lab_bundle":"2a5863271114","last_ok":"2026-10-30T04:44:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":13,"role":"primary"}}
```
