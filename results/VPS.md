# VPS · 2026-10-31 16:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 18h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 0h · restarts 0 · CPU 6.6% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 18h · restarts 50 · CPU 1.6% · mem 94 MiB of 256 MiB (37%)
- **db** running (healthy) · up 13d 0h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 1h 22m · restarts 6 · CPU 10.5% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2d 18h · restarts 15 · CPU 1.2% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 18h · restarts 15 · CPU 135.8% · mem 303 MiB of 384 MiB (79%)
- **research** running · up 2d 18h · restarts 15 · CPU 0.0% · mem 960 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 5d 3h · restarts 0 · CPU 1.9% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ aef9c28 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-31 16:47 UTC (0m ago) · HEAD last moved 10-31 16:40 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 16:47 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 16:45 UTC (2m ago), exit 0, 5.7 s
- trader_autodeploy: last 10-31 16:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 16:48 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 16:47 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T16:48:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"aef9c28","head_moved":"2026-10-31T16:40:43+00:00","last_fetch":"2026-10-31T16:47:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":239392},{"commit":null,"cpu_pct":6.58,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1124560},{"commit":null,"cpu_pct":1.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":93.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":239569},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.7,"restarts":0,"service":"db","state":"running","uptime_s":1124560},{"commit":null,"cpu_pct":10.54,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":394.2,"restarts":6,"service":"harvester","state":"running","uptime_s":4976},{"commit":null,"cpu_pct":1.16,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":239607},{"commit":null,"cpu_pct":135.84,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":303.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":239622},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":959.6,"restarts":15,"service":"research","state":"running","uptime_s":239568},{"commit":"efc9857b8379","cpu_pct":1.94,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":444026}],"cron":{"lab_ops":{"at":"2026-10-31T16:47:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T16:45:07+00:00","exit":0,"seconds":5.7},"trader_autodeploy":{"at":"2026-10-31T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T16:47:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T16:48:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
