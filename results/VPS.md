# VPS · 2026-10-18 08:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 57m · restarts 2 · CPU 0.0% · mem 75 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 13h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 59m · restarts 2 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 11h 35m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 28m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 59m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 59m · restarts 2 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 1h 59m · restarts 2 · CPU 228.8% · mem 2467 MiB of 4608 MiB (54%)
- **trader** running (healthy) · up 11h 30m · restarts 0 · CPU 0.3% · mem 187 MiB of 256 MiB (73%)

## Disk
- data/: 6.09 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 49a107a (code c46c321) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 08:22 UTC (0m ago) · HEAD last moved 10-18 08:13 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 08:22 UTC (0m ago), exit 0, 1.6 s
- lab_watchdog: last 10-18 08:20 UTC (2m ago), exit 0, 4.8 s
- trader_autodeploy: last 10-18 08:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 08:22 UTC (1m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 253 task(s), about 0.1 h · status 10-18 08:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T08:23:01+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"c46c321","commit":"49a107a","head_moved":"2026-10-18T08:13:40+00:00","last_fetch":"2026-10-18T08:22:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":74.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":7032},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":651911},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":2,"service":"dashboard","state":"running","uptime_s":7165},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.9,"restarts":0,"service":"db","state":"running","uptime_s":41704},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.3,"restarts":10,"service":"harvester","state":"running","uptime_s":1715},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":7184},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":7184},{"commit":null,"cpu_pct":228.76,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2466.8,"restarts":2,"service":"research","state":"running","uptime_s":7181},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":187.2,"restarts":0,"service":"trader","state":"running","uptime_s":41415}],"cron":{"lab_ops":{"at":"2026-10-18T08:22:03+00:00","exit":0,"seconds":1.6},"lab_watchdog":{"at":"2026-10-18T08:20:06+00:00","exit":0,"seconds":4.8},"trader_autodeploy":{"at":"2026-10-18T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.09,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":253,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T08:22:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T08:22:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
