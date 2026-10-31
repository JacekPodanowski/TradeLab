# VPS · 2026-10-31 16:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 17h · restarts 15 · CPU 0.0% · mem 234 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 12d 23h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 17h · restarts 50 · CPU 28.4% · mem 106 MiB of 256 MiB (41%)
- **db** running (healthy) · up 12d 23h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 50m · restarts 6 · CPU 14.7% · mem 425 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 2d 18h · restarts 15 · CPU 0.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 18h · restarts 15 · CPU 0.0% · mem 293 MiB of 384 MiB (76%)
- **research** running · up 2d 17h · restarts 15 · CPU 0.0% · mem 970 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 2h · restarts 0 · CPU 17.6% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ 4a19df4 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 16:14 UTC (0m ago) · HEAD last moved 10-31 16:09 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 16:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 16:15 UTC (0m ago), exit 0, 5.9 s
- trader_autodeploy: last 10-31 16:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 16:14 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 16:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T16:15:08+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"4a19df4","head_moved":"2026-10-31T16:09:40+00:00","last_fetch":"2026-10-31T16:14:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":234.5,"restarts":15,"service":"analyzer","state":"running","uptime_s":237417},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":1122584},{"commit":null,"cpu_pct":28.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":106.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":237593},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.2,"restarts":0,"service":"db","state":"running","uptime_s":1122584},{"commit":null,"cpu_pct":14.67,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":424.8,"restarts":6,"service":"harvester","state":"running","uptime_s":3000},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":237632},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":293.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":237646},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":970.1,"restarts":15,"service":"research","state":"running","uptime_s":237592},{"commit":"efc9857b8379","cpu_pct":17.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.9,"restarts":0,"service":"trader","state":"running","uptime_s":442050}],"cron":{"lab_ops":{"at":"2026-10-31T16:14:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T16:15:07+00:00","exit":0,"seconds":5.9},"trader_autodeploy":{"at":"2026-10-31T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T16:14:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T16:14:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
