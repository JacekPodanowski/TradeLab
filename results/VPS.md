# VPS · 2026-10-30 17:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 18h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 0h · restarts 0 · CPU 42.5% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 18h · restarts 50 · CPU 0.3% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 0h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 1h 22m · restarts 20 · CPU 25.0% · mem 419 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 18h · restarts 15 · CPU 0.9% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 18h · restarts 15 · CPU 0.0% · mem 202 MiB of 320 MiB (63%)
- **research** running · up 1d 18h · restarts 15 · CPU 0.0% · mem 850 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4d 3h · restarts 0 · CPU 64.8% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ 54dd3fa (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 17:01 UTC (0m ago) · HEAD last moved 10-30 16:52 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 17:00 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 17:00 UTC (0m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-30 16:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · OFFLINE (lab-sync saw it 10-30 16:59 UTC (1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 17:01 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T17:01:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"54dd3fa","head_moved":"2026-10-30T16:52:08+00:00","last_fetch":"2026-10-30T17:01:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":180.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":153771},{"commit":null,"cpu_pct":42.46,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1038938},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":153947},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.0,"restarts":0,"service":"db","state":"running","uptime_s":1038938},{"commit":null,"cpu_pct":25.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":418.8,"restarts":20,"service":"harvester","state":"running","uptime_s":4952},{"commit":null,"cpu_pct":0.95,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":153986},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":202.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":154000},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":849.6,"restarts":15,"service":"research","state":"running","uptime_s":153946},{"commit":"efc9857b8379","cpu_pct":64.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":358404}],"cron":{"lab_ops":{"at":"2026-10-30T17:00:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T17:00:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-30T16:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T17:01:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T16:59:27+00:00","mode":"<hidden>","online":false,"orders":0,"positions":6,"role":"primary"}}
```
