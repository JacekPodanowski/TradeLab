# VPS · 2026-10-18 01:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 1 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 9m · restarts 1 · CPU 0.5% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 4h 42m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 46m · restarts 3 · CPU 0.1% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 10m · restarts 1 · CPU 4.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 1 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 8m · restarts 1 · CPU 114.4% · mem 1028 MiB of 4608 MiB (22%)
- **trader** running (healthy) · up 4h 37m · restarts 0 · CPU 10.4% · mem 170 MiB of 256 MiB (66%)

## Disk
- data/: 6.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 96f3989 (code 18b8892) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 01:29 UTC (0m ago) · HEAD last moved 10-18 01:29 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 01:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 01:30 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-18 01:07 UTC (22m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 01:29 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 437938f10fd1 · Lab 437938f10fd1 · the same

## Research
- ON (default: default on) · queue 171 task(s), about 0.2 h · status 10-18 01:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T01:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"18b8892","commit":"96f3989","head_moved":"2026-10-18T01:29:17+00:00","last_fetch":"2026-10-18T01:29:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":555},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":627132},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":1,"service":"dashboard","state":"running","uptime_s":578},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":16925},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":3,"service":"harvester","state":"running","uptime_s":2769},{"commit":null,"cpu_pct":4.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":1,"service":"lab-api","state":"running","uptime_s":604},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.0,"restarts":1,"service":"lab-sync","state":"running","uptime_s":620},{"commit":null,"cpu_pct":114.38,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1028.1,"restarts":1,"service":"research","state":"running","uptime_s":538},{"commit":"a21d6984b525","cpu_pct":10.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":170.1,"restarts":0,"service":"trader","state":"running","uptime_s":16636}],"cron":{"lab_ops":{"at":"2026-10-18T01:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T01:30:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-18T01:07:05+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":171,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T01:29:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"437938f10fd1","bundle_pending":null,"lab_bundle":"437938f10fd1","last_ok":"2026-10-18T01:29:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
