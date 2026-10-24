# VPS · 2026-10-24 01:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 28 · CPU 0.8% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 10m · restarts 26 · CPU 11.6% · mem 405 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 10m · restarts 6 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 6 · CPU 0.0% · mem 104 MiB of 256 MiB (40%)
- **research** running · up 10m · restarts 6 · CPU 105.0% · mem 848 MiB of 6144 MiB (14%)
- **trader** running (healthy) · up 1d 15h · restarts 0 · CPU 4.8% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 1a9fffe (code 8174b23) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-24 01:24 UTC (0m ago) · HEAD last moved 10-24 01:14 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8174b23 · dashboard 8174b23 · lab-api 8174b23 · lab-sync 8174b23 · research 8174b23 · trader efc9857 · main's code 8174b23

## Cron
- lab_ops: last 10-24 01:24 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 01:25 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-24 01:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 01:24 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 01:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T01:25:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"8174b23","commit":"1a9fffe","head_moved":"2026-10-24T01:14:20+00:00","last_fetch":"2026-10-24T01:24:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8174b23","dashboard":"8174b23","lab-api":"8174b23","lab-sync":"8174b23","research":"8174b23","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":464381},{"commit":null,"cpu_pct":0.76,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":28,"service":"dashboard","state":"running","uptime_s":609},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.9,"restarts":0,"service":"db","state":"running","uptime_s":464381},{"commit":null,"cpu_pct":11.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":405.4,"restarts":26,"service":"harvester","state":"running","uptime_s":653},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.3,"restarts":6,"service":"lab-api","state":"running","uptime_s":606},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.6,"restarts":6,"service":"lab-sync","state":"running","uptime_s":652},{"commit":null,"cpu_pct":105.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":847.9,"restarts":6,"service":"research","state":"running","uptime_s":635},{"commit":"efc9857b8379","cpu_pct":4.81,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":140597}],"cron":{"lab_ops":{"at":"2026-10-24T01:24:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T01:25:04+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-24T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T01:24:27+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T01:24:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
