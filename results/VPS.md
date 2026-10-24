# VPS · 2026-10-24 02:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 53m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 54m · restarts 28 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 9h · restarts 0 · CPU 5.2% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 24m · restarts 27 · CPU 3.1% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 54m · restarts 6 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 6 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 54m · restarts 6 · CPU 0.0% · mem 243 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 15h · restarts 0 · CPU 0.8% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.4 of 95.8 GB used

## Checkout
- main @ 623f342 (code 8174b23) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 02:08 UTC (0m ago) · HEAD last moved 10-24 02:01 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8174b23 · dashboard 8174b23 · lab-api 8174b23 · lab-sync 8174b23 · research 8174b23 · trader efc9857 · main's code 8174b23

## Cron
- lab_ops: last 10-24 02:08 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 02:05 UTC (4m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-24 02:07 UTC (2m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 02:08 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 02:08 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T02:09:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8174b23","commit":"623f342","head_moved":"2026-10-24T02:01:36+00:00","last_fetch":"2026-10-24T02:08:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8174b23","dashboard":"8174b23","lab-api":"8174b23","lab-sync":"8174b23","research":"8174b23","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":3192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":467021},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":28,"service":"dashboard","state":"running","uptime_s":3248},{"commit":null,"cpu_pct":5.15,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.0,"restarts":0,"service":"db","state":"running","uptime_s":467021},{"commit":null,"cpu_pct":3.08,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.8,"restarts":27,"service":"harvester","state":"running","uptime_s":1491},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.3,"restarts":6,"service":"lab-api","state":"running","uptime_s":3246},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":3292},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":243.2,"restarts":6,"service":"research","state":"running","uptime_s":3275},{"commit":"efc9857b8379","cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":143236}],"cron":{"lab_ops":{"at":"2026-10-24T02:08:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T02:05:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-24T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T02:08:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T02:08:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
