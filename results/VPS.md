# VPS · 2026-10-23 00:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 21m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 8h · restarts 0 · CPU 6.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 25m · restarts 26 · CPU 0.2% · mem 104 MiB of 256 MiB (41%)
- **db** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 3m · restarts 16 · CPU 2.1% · mem 482 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 10h 25m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 26m · restarts 4 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 10h 25m · restarts 4 · CPU 369.6% · mem 1298 MiB of 6144 MiB (21%)
- **trader** running (healthy) · up 14h 15m · restarts 0 · CPU 5.8% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 019258c (code ed836c7) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-23 00:36 UTC (0m ago) · HEAD last moved 10-23 00:27 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 00:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 00:35 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-23 00:07 UTC (29m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 00:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 6 task(s), about 0.0 h · status 10-23 00:37 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T00:37:01+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"ed836c7","commit":"019258c","head_moved":"2026-10-23T00:27:01+00:00","last_fetch":"2026-10-23T00:36:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.4,"restarts":4,"service":"analyzer","state":"running","uptime_s":37269},{"commit":null,"cpu_pct":6.7,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":375098},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.0,"restarts":26,"service":"dashboard","state":"running","uptime_s":37535},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":375098},{"commit":null,"cpu_pct":2.06,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":481.6,"restarts":16,"service":"harvester","state":"running","uptime_s":3794},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":37534},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.9,"restarts":4,"service":"lab-sync","state":"running","uptime_s":37566},{"commit":null,"cpu_pct":369.64,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":1298.4,"restarts":4,"service":"research","state":"running","uptime_s":37525},{"commit":"efc9857b8379","cpu_pct":5.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.8,"restarts":0,"service":"trader","state":"running","uptime_s":51313}],"cron":{"lab_ops":{"at":"2026-10-23T00:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T00:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-23T00:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":6,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T00:37:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T00:36:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
