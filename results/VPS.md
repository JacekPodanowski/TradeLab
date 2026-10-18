# VPS · 2026-10-18 07:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 13m · restarts 2 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 15m · restarts 2 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10h 51m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 48m · restarts 9 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 15m · restarts 2 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 15m · restarts 2 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 1h 15m · restarts 2 · CPU 105.0% · mem 2512 MiB of 4608 MiB (55%)
- **trader** running (healthy) · up 10h 46m · restarts 0 · CPU 0.6% · mem 189 MiB of 256 MiB (74%)

## Disk
- data/: 6.09 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ d0f2070 (code c46c321) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 07:39 UTC (0m ago) · HEAD last moved 10-18 07:26 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 07:38 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 07:35 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-18 07:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 07:38 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 425 task(s), about 0.1 h · status 10-18 07:39 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T07:39:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"c46c321","commit":"d0f2070","head_moved":"2026-10-18T07:26:29+00:00","last_fetch":"2026-10-18T07:39:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":4394},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":649273},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":2,"service":"dashboard","state":"running","uptime_s":4527},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.5,"restarts":0,"service":"db","state":"running","uptime_s":39066},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":9,"service":"harvester","state":"running","uptime_s":2891},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":4546},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":4547},{"commit":null,"cpu_pct":104.97,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2511.9,"restarts":2,"service":"research","state":"running","uptime_s":4543},{"commit":"a21d6984b525","cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":189.4,"restarts":0,"service":"trader","state":"running","uptime_s":38777}],"cron":{"lab_ops":{"at":"2026-10-18T07:38:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T07:35:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-18T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.09,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":425,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T07:39:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T07:38:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
