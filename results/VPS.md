# VPS · 2026-10-30 15:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 17h · restarts 15 · CPU 0.0% · mem 177 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 17h · restarts 50 · CPU 0.5% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 23h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 5m · restarts 20 · CPU 4.2% · mem 417 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 17h · restarts 15 · CPU 0.5% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 17h · restarts 15 · CPU 0.0% · mem 201 MiB of 320 MiB (63%)
- **research** running · up 1d 17h · restarts 15 · CPU 125.9% · mem 1144 MiB of 4096 MiB (28%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 7.9% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ 1fcaf48 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 15:43 UTC (0m ago) · HEAD last moved 10-30 15:33 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 15:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 15:40 UTC (3m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-30 15:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 15:43 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 15:42 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T15:44:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"1fcaf48","head_moved":"2026-10-30T15:33:10+00:00","last_fetch":"2026-10-30T15:43:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":177.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":149151},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1034319},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":149328},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.7,"restarts":0,"service":"db","state":"running","uptime_s":1034319},{"commit":null,"cpu_pct":4.25,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":417.2,"restarts":20,"service":"harvester","state":"running","uptime_s":333},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.6,"restarts":15,"service":"lab-api","state":"running","uptime_s":149366},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":200.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":149381},{"commit":null,"cpu_pct":125.88,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1143.8,"restarts":15,"service":"research","state":"running","uptime_s":149327},{"commit":"efc9857b8379","cpu_pct":7.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.1,"restarts":0,"service":"trader","state":"running","uptime_s":353785}],"cron":{"lab_ops":{"at":"2026-10-30T15:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T15:40:04+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-30T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T15:42:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T15:43:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
