# VPS · 2026-10-29 22:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 0h · restarts 15 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 0h · restarts 50 · CPU 0.5% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 11d 6h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 18m · restarts 10 · CPU 20.4% · mem 450 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1d 0h · restarts 15 · CPU 0.7% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1d 0h · restarts 15 · CPU 0.0% · mem 171 MiB of 320 MiB (53%)
- **research** running · up 1d 0h · restarts 15 · CPU 0.0% · mem 643 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 9h · restarts 0 · CPU 12.2% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.2 of 95.8 GB used

## Checkout
- main @ 22fe055 (code 8e000b2) · behind main 0 (as of the last fetch) · 28 changed tracked file(s)
- last fetch 10-29 22:31 UTC (0m ago) · HEAD last moved 10-29 22:16 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 22:30 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 22:30 UTC (0m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-29 22:07 UTC (24m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 22:30 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 22:30 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T22:31:01+00:00","checkout":{"behind":0,"branch":"main","changed":28,"code_commit":"8e000b2","commit":"22fe055","head_moved":"2026-10-29T22:16:09+00:00","last_fetch":"2026-10-29T22:31:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":174.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":87170},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":972338},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":87347},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.0,"restarts":0,"service":"db","state":"running","uptime_s":972338},{"commit":null,"cpu_pct":20.44,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":449.8,"restarts":10,"service":"harvester","state":"running","uptime_s":1101},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.6,"restarts":15,"service":"lab-api","state":"running","uptime_s":87385},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":170.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":87400},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":643.1,"restarts":15,"service":"research","state":"running","uptime_s":87346},{"commit":"efc9857b8379","cpu_pct":12.2,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":291804}],"cron":{"lab_ops":{"at":"2026-10-29T22:30:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T22:30:03+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-29T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T22:30:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T22:30:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
