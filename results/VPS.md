# VPS · 2026-10-29 15:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17h 14m · restarts 15 · CPU 0.0% · mem 91 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 17h 17m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 23h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 51m · restarts 5 · CPU 5.0% · mem 434 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 17h 18m · restarts 15 · CPU 1.5% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 17h 18m · restarts 15 · CPU 0.1% · mem 153 MiB of 320 MiB (48%)
- **research** running · up 17h 17m · restarts 15 · CPU 0.3% · mem 618 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 3d 2h · restarts 0 · CPU 7.5% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.0 of 95.8 GB used

## Checkout
- main @ 05ebafb (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-29 15:32 UTC (0m ago) · HEAD last moved 10-29 15:27 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 15:32 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 15:30 UTC (2m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-29 15:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 15:32 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 15:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T15:33:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"05ebafb","head_moved":"2026-10-29T15:27:39+00:00","last_fetch":"2026-10-29T15:32:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":90.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":62092},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":947260},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":62269},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.7,"restarts":0,"service":"db","state":"running","uptime_s":947260},{"commit":null,"cpu_pct":5.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":433.9,"restarts":5,"service":"harvester","state":"running","uptime_s":3087},{"commit":null,"cpu_pct":1.48,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.6,"restarts":15,"service":"lab-api","state":"running","uptime_s":62307},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":152.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":62322},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":618.0,"restarts":15,"service":"research","state":"running","uptime_s":62268},{"commit":"efc9857b8379","cpu_pct":7.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.7,"restarts":0,"service":"trader","state":"running","uptime_s":266726}],"cron":{"lab_ops":{"at":"2026-10-29T15:32:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T15:30:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-29T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T15:32:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T15:32:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
