# VPS · 2026-10-30 12:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 14h · restarts 15 · CPU 0.0% · mem 177 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 14h · restarts 50 · CPU 0.4% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 11d 20h · restarts 0 · CPU 5.1% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 44m · restarts 17 · CPU 3.7% · mem 399 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 14h · restarts 15 · CPU 0.5% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 14h · restarts 15 · CPU 0.0% · mem 194 MiB of 320 MiB (61%)
- **research** running · up 1d 14h · restarts 15 · CPU 101.8% · mem 982 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 3d 23h · restarts 0 · CPU 4.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 0699f7b (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 12:36 UTC (0m ago) · HEAD last moved 10-30 12:24 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 12:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 12:35 UTC (1m ago), exit 0, 3.4 s
- trader_autodeploy: last 10-30 12:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 12:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 1 task(s) · status 10-30 12:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T12:37:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"0699f7b","head_moved":"2026-10-30T12:24:44+00:00","last_fetch":"2026-10-30T12:36:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":177.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":137931},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1023099},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.4,"restarts":50,"service":"dashboard","state":"running","uptime_s":138107},{"commit":null,"cpu_pct":5.11,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.6,"restarts":0,"service":"db","state":"running","uptime_s":1023099},{"commit":null,"cpu_pct":3.72,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":399.4,"restarts":17,"service":"harvester","state":"running","uptime_s":2651},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":138146},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":194.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":138160},{"commit":null,"cpu_pct":101.79,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":981.8,"restarts":15,"service":"research","state":"running","uptime_s":138106},{"commit":"efc9857b8379","cpu_pct":4.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":342565}],"cron":{"lab_ops":{"at":"2026-10-30T12:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T12:35:04+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-10-30T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":null,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T12:36:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T12:36:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
