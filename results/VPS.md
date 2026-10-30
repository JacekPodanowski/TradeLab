# VPS · 2026-10-30 16:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 17h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 23h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 1d 18h · restarts 50 · CPU 8.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 23h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 38m · restarts 20 · CPU 13.8% · mem 406 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 18h · restarts 15 · CPU 0.2% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 18h · restarts 15 · CPU 0.0% · mem 183 MiB of 320 MiB (57%)
- **research** running · up 1d 18h · restarts 15 · CPU 0.8% · mem 842 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 14.5% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ d736be8 (code 8e000b2) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-30 16:16 UTC (0m ago) · HEAD last moved 10-30 16:04 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 16:16 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 16:15 UTC (1m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-30 16:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 16:16 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 16:17 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T16:17:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"8e000b2","commit":"d736be8","head_moved":"2026-10-30T16:04:45+00:00","last_fetch":"2026-10-30T16:16:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":180.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":151131},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":2.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":1036299},{"commit":null,"cpu_pct":8.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":151308},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.7,"restarts":0,"service":"db","state":"running","uptime_s":1036299},{"commit":null,"cpu_pct":13.8,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":405.8,"restarts":20,"service":"harvester","state":"running","uptime_s":2313},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.3,"restarts":15,"service":"lab-api","state":"running","uptime_s":151346},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":183.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":151361},{"commit":null,"cpu_pct":0.79,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":842.0,"restarts":15,"service":"research","state":"running","uptime_s":151307},{"commit":"efc9857b8379","cpu_pct":14.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":355765}],"cron":{"lab_ops":{"at":"2026-10-30T16:16:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T16:15:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-30T16:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T16:17:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T16:16:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
