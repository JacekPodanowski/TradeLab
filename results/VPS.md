# VPS · 2026-10-23 01:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 54m · restarts 4 · CPU 0.0% · mem 17 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 3 MiB of 64 MiB (4%)
- **dashboard** running (healthy) · up 10h 58m · restarts 26 · CPU 0.9% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 8h · restarts 0 · CPU 0.1% · mem 22 MiB of 128 MiB (17%)
- **harvester** running · up 1h 36m · restarts 16 · CPU 6.9% · mem 332 MiB of 1024 MiB (32%)
- **lab-api** running (healthy) · up 10h 58m · restarts 4 · CPU 0.7% · mem 17 MiB of 256 MiB (7%)
- **lab-sync** running · up 10h 59m · restarts 4 · CPU 0.7% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 10h 58m · restarts 4 · CPU 109.3% · mem 2017 MiB of 6144 MiB (33%)
- **trader** running (healthy) · up 14h 48m · restarts 0 · CPU 5.3% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 32613cf (code ed836c7) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-23 01:09 UTC (0m ago) · HEAD last moved 10-23 00:58 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 01:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 01:10 UTC (-1m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-23 01:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 01:09 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-23 01:10 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T01:10:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"ed836c7","commit":"32613cf","head_moved":"2026-10-23T00:58:48+00:00","last_fetch":"2026-10-23T01:09:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":16.7,"restarts":4,"service":"analyzer","state":"running","uptime_s":39250},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":2.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":377079},{"commit":null,"cpu_pct":0.86,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.7,"restarts":26,"service":"dashboard","state":"running","uptime_s":39516},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":21.6,"restarts":0,"service":"db","state":"running","uptime_s":377079},{"commit":null,"cpu_pct":6.91,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":332.0,"restarts":16,"service":"harvester","state":"running","uptime_s":5775},{"commit":null,"cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.9,"restarts":4,"service":"lab-api","state":"running","uptime_s":39515},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.2,"restarts":4,"service":"lab-sync","state":"running","uptime_s":39547},{"commit":null,"cpu_pct":109.31,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":2017.3,"restarts":4,"service":"research","state":"running","uptime_s":39506},{"commit":"efc9857b8379","cpu_pct":5.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.5,"restarts":0,"service":"trader","state":"running","uptime_s":53294}],"cron":{"lab_ops":{"at":"2026-10-23T01:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T01:10:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-23T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T01:10:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T01:09:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
