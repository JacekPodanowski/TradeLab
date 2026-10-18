# VPS · 2026-10-18 06:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 2 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 11h · restarts 0 · CPU 3.8% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 10m · restarts 2 · CPU 0.4% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 9h 46m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 44m · restarts 8 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 10m · restarts 2 · CPU 2.0% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 2 · CPU 0.1% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 10m · restarts 2 · CPU 106.6% · mem 2082 MiB of 4608 MiB (45%)
- **trader** running (healthy) · up 9h 41m · restarts 0 · CPU 0.7% · mem 195 MiB of 256 MiB (76%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 48bd682 (code c46c321) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-18 06:33 UTC (0m ago) · HEAD last moved 10-18 06:23 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 06:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 06:30 UTC (3m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-18 06:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 06:33 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 587 task(s), about 0.2 h · status 10-18 06:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T06:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"c46c321","commit":"48bd682","head_moved":"2026-10-18T06:23:25+00:00","last_fetch":"2026-10-18T06:33:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":493},{"commit":null,"cpu_pct":3.8,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":645372},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":2,"service":"dashboard","state":"running","uptime_s":626},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":35165},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":8,"service":"harvester","state":"running","uptime_s":2668},{"commit":null,"cpu_pct":1.98,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":646},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":646},{"commit":null,"cpu_pct":106.6,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2081.8,"restarts":2,"service":"research","state":"running","uptime_s":642},{"commit":"a21d6984b525","cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":194.7,"restarts":0,"service":"trader","state":"running","uptime_s":34876}],"cron":{"lab_ops":{"at":"2026-10-18T06:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T06:30:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-18T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.2,"queue_tasks":587,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T06:33:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T06:33:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
