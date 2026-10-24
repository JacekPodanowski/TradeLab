# VPS · 2026-10-24 01:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 9h · restarts 0 · CPU 4.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 28 · CPU 1.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 9h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 21m · restarts 26 · CPU 2.8% · mem 444 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 21m · restarts 6 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 6 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 21m · restarts 6 · CPU 120.8% · mem 226 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 15h · restarts 0 · CPU 10.4% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 6767752 (code 8174b23) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 01:35 UTC (0m ago) · HEAD last moved 10-24 01:30 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8174b23 · dashboard 8174b23 · lab-api 8174b23 · lab-sync 8174b23 · research 8174b23 · trader efc9857 · main's code 8174b23

## Cron
- lab_ops: last 10-24 01:35 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 01:35 UTC (0m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-24 01:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 01:35 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 01:34 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T01:36:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8174b23","commit":"6767752","head_moved":"2026-10-24T01:30:05+00:00","last_fetch":"2026-10-24T01:35:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8174b23","dashboard":"8174b23","lab-api":"8174b23","lab-sync":"8174b23","research":"8174b23","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":1211},{"commit":null,"cpu_pct":4.1,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":465040},{"commit":null,"cpu_pct":1.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":28,"service":"dashboard","state":"running","uptime_s":1267},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.0,"restarts":0,"service":"db","state":"running","uptime_s":465040},{"commit":null,"cpu_pct":2.82,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":444.4,"restarts":26,"service":"harvester","state":"running","uptime_s":1312},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.3,"restarts":6,"service":"lab-api","state":"running","uptime_s":1265},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.0,"restarts":6,"service":"lab-sync","state":"running","uptime_s":1311},{"commit":null,"cpu_pct":120.75,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":226.1,"restarts":6,"service":"research","state":"running","uptime_s":1294},{"commit":"efc9857b8379","cpu_pct":10.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":141255}],"cron":{"lab_ops":{"at":"2026-10-24T01:35:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T01:35:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-24T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T01:34:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T01:35:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
