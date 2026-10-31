# VPS · 2026-10-31 11:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 13h · restarts 15 · CPU 0.0% · mem 41 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 12d 18h · restarts 0 · CPU 7.3% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 13h · restarts 50 · CPU 0.3% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 12d 18h · restarts 0 · CPU 0.0% · mem 24 MiB of 128 MiB (19%)
- **harvester** running · up 1h 10m · restarts 3 · CPU 18.6% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2d 13h · restarts 15 · CPU 0.4% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 13h · restarts 15 · CPU 0.0% · mem 219 MiB of 384 MiB (57%)
- **research** running · up 2d 13h · restarts 15 · CPU 3.5% · mem 1007 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 4d 21h · restarts 0 · CPU 0.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.7 of 95.8 GB used

## Checkout
- main @ dfba2fb (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 11:18 UTC (0m ago) · HEAD last moved 10-31 11:10 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 11:18 UTC (0m ago), exit 0, 1.2 s
- lab_watchdog: last 10-31 11:15 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-31 11:07 UTC (11m ago), exit 0, 6.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 11:18 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 11:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T11:19:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"dfba2fb","head_moved":"2026-10-31T11:10:32+00:00","last_fetch":"2026-10-31T11:18:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":40.9,"restarts":15,"service":"analyzer","state":"running","uptime_s":219652},{"commit":null,"cpu_pct":7.35,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1104820},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":219829},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":24.3,"restarts":0,"service":"db","state":"running","uptime_s":1104820},{"commit":null,"cpu_pct":18.62,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":377.6,"restarts":3,"service":"harvester","state":"running","uptime_s":4222},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":219867},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":219.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":219882},{"commit":null,"cpu_pct":3.55,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1007.0,"restarts":15,"service":"research","state":"running","uptime_s":219828},{"commit":"efc9857b8379","cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":424286}],"cron":{"lab_ops":{"at":"2026-10-31T11:18:04+00:00","exit":0,"seconds":1.2},"lab_watchdog":{"at":"2026-10-31T11:15:05+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-31T11:07:08+00:00","exit":0,"seconds":6.5}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T11:18:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T11:18:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
