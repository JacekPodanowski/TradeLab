# VPS · 2026-10-31 12:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 14h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 19h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 14h · restarts 50 · CPU 0.5% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 12d 19h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 46m · restarts 4 · CPU 5.2% · mem 473 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 2d 14h · restarts 15 · CPU 0.6% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 14h · restarts 15 · CPU 0.0% · mem 234 MiB of 384 MiB (61%)
- **research** running · up 2d 14h · restarts 15 · CPU 0.0% · mem 992 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 4d 22h · restarts 0 · CPU 97.2% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.8 of 95.8 GB used

## Checkout
- main @ 5c202cc (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 12:24 UTC (0m ago) · HEAD last moved 10-31 12:13 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 12:24 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-31 12:25 UTC (0m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-31 12:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 12:24 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 12:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T12:25:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"5c202cc","head_moved":"2026-10-31T12:13:06+00:00","last_fetch":"2026-10-31T12:24:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":223612},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1108779},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":223788},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.1,"restarts":0,"service":"db","state":"running","uptime_s":1108779},{"commit":null,"cpu_pct":5.19,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":472.9,"restarts":4,"service":"harvester","state":"running","uptime_s":2764},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":223827},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":234.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":223841},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":991.7,"restarts":15,"service":"research","state":"running","uptime_s":223787},{"commit":"efc9857b8379","cpu_pct":97.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.1,"restarts":0,"service":"trader","state":"running","uptime_s":428245}],"cron":{"lab_ops":{"at":"2026-10-31T12:24:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-31T12:25:01+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-31T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T12:24:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T12:24:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
