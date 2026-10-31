# VPS · 2026-10-31 05:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 7h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 13h · restarts 0 · CPU 8.8% · mem 9 MiB of 64 MiB (14%)
- **dashboard** running (healthy) · up 2d 7h · restarts 50 · CPU 0.2% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 13h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 1h 14m · restarts 28 · CPU 5.5% · mem 425 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 2d 7h · restarts 15 · CPU 0.2% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 7h · restarts 15 · CPU 0.1% · mem 215 MiB of 384 MiB (56%)
- **research** running · up 2d 7h · restarts 15 · CPU 0.1% · mem 882 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 4d 16h · restarts 0 · CPU 38.1% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.4 of 95.8 GB used

## Checkout
- main @ eabc522 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 05:39 UTC (0m ago) · HEAD last moved 10-31 05:25 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 05:39 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-31 05:40 UTC (-1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-31 05:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 05:39 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 05:40 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T05:40:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"eabc522","head_moved":"2026-10-31T05:25:11+00:00","last_fetch":"2026-10-31T05:39:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":199311},{"commit":null,"cpu_pct":8.78,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1084479},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":199487},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.1,"restarts":0,"service":"db","state":"running","uptime_s":1084479},{"commit":null,"cpu_pct":5.49,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":425.2,"restarts":28,"service":"harvester","state":"running","uptime_s":4463},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.8,"restarts":15,"service":"lab-api","state":"running","uptime_s":199526},{"commit":null,"cpu_pct":0.1,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":214.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":199540},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":881.7,"restarts":15,"service":"research","state":"running","uptime_s":199486},{"commit":"efc9857b8379","cpu_pct":38.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.2,"restarts":0,"service":"trader","state":"running","uptime_s":403944}],"cron":{"lab_ops":{"at":"2026-10-31T05:39:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-31T05:40:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-31T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T05:40:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-31T05:39:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
