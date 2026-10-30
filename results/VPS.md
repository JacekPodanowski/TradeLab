# VPS · 2026-10-30 18:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 20h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 20h · restarts 50 · CPU 22.9% · mem 26 MiB of 256 MiB (10%)
- **db** running (healthy) · up 12d 2h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 11m · restarts 22 · CPU 15.8% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1d 20h · restarts 15 · CPU 2.8% · mem 24 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 20h · restarts 15 · CPU 0.1% · mem 195 MiB of 320 MiB (61%)
- **research** running · up 1d 20h · restarts 15 · CPU 0.1% · mem 1005 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 4d 5h · restarts 0 · CPU 23.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.2 of 95.8 GB used

## Checkout
- main @ 6212daa (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 18:50 UTC (0m ago) · HEAD last moved 10-30 18:41 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 18:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 18:50 UTC (0m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-30 18:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 18:50 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 18:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T18:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"6212daa","head_moved":"2026-10-30T18:41:52+00:00","last_fetch":"2026-10-30T18:50:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":160371},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1045538},{"commit":null,"cpu_pct":22.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":26.5,"restarts":50,"service":"dashboard","state":"running","uptime_s":160547},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1045538},{"commit":null,"cpu_pct":15.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":422.3,"restarts":22,"service":"harvester","state":"running","uptime_s":711},{"commit":null,"cpu_pct":2.81,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":24.0,"restarts":15,"service":"lab-api","state":"running","uptime_s":160586},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":195.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":160600},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1005.0,"restarts":15,"service":"research","state":"running","uptime_s":160546},{"commit":"efc9857b8379","cpu_pct":23.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":365004}],"cron":{"lab_ops":{"at":"2026-10-30T18:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T18:50:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-30T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T18:50:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T18:50:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
