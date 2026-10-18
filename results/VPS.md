# VPS · 2026-10-18 08:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 19m · restarts 2 · CPU 0.0% · mem 75 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 13h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 2h 21m · restarts 2 · CPU 0.3% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 11h 57m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 50m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 21m · restarts 2 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 21m · restarts 2 · CPU 1.2% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 2h 21m · restarts 2 · CPU 264.9% · mem 2821 MiB of 4608 MiB (61%)
- **trader** running (healthy) · up 11h 52m · restarts 0 · CPU 31.5% · mem 184 MiB of 256 MiB (72%)

## Disk
- data/: 6.09 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ a7d281e (code c46c321) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-18 08:44 UTC (0m ago) · HEAD last moved 10-18 08:29 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 08:44 UTC (0m ago), exit 0, 0.7 s
- lab_watchdog: last 10-18 08:45 UTC (-1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-18 08:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 08:45 UTC (-1m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 153 task(s), about 0.1 h · status 10-18 08:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T08:45:01+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"c46c321","commit":"a7d281e","head_moved":"2026-10-18T08:29:27+00:00","last_fetch":"2026-10-18T08:44:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":74.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":8353},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":653231},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.4,"restarts":2,"service":"dashboard","state":"running","uptime_s":8485},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.9,"restarts":0,"service":"db","state":"running","uptime_s":43025},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.3,"restarts":10,"service":"harvester","state":"running","uptime_s":3035},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":8505},{"commit":null,"cpu_pct":1.24,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":8505},{"commit":null,"cpu_pct":264.95,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2821.1,"restarts":2,"service":"research","state":"running","uptime_s":8501},{"commit":"a21d6984b525","cpu_pct":31.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":184.2,"restarts":0,"service":"trader","state":"running","uptime_s":42735}],"cron":{"lab_ops":{"at":"2026-10-18T08:44:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-18T08:45:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-18T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.09,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":153,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T08:44:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T08:45:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
