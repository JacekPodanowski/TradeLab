# VPS · 2026-10-16 02:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 27m · restarts 9 · CPU 0.0% · mem 41 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 7h · restarts 0 · CPU 0.0% · mem 29 MiB of 320 MiB (9%)
- **harvester** running · up 3h 19m · restarts 1 · CPU 44.9% · mem 533 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 1h 27m · restarts 9 · CPU 0.3% · mem 57 MiB of 256 MiB (22%)
- **lab-sync** running · up 1h 27m · restarts 9 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 1h 25m · restarts 9 · CPU 370.3% · mem 2070 MiB of 5632 MiB (37%)
- **trader** running (healthy) · up 15h 25m · restarts 0 · CPU 0.5% · mem 85 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ adad9aa (code 06bbd01) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-16 02:43 UTC (0m ago) · HEAD last moved 10-16 02:36 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 02:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 02:40 UTC (4m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-16 02:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 02:43 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 2b684320d5f1 · Lab 2b684320d5f1 · the same

## Research
- ON (default: default on) · queue 31 task(s), about 0.0 h · status 10-16 02:44 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T02:44:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"06bbd01","commit":"adad9aa","head_moved":"2026-10-16T02:36:19+00:00","last_fetch":"2026-10-16T02:43:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":41.3,"restarts":9,"service":"analyzer","state":"running","uptime_s":5240},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":458774},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.2,"restarts":0,"service":"db","state":"running","uptime_s":372760},{"commit":null,"cpu_pct":44.86,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":533.1,"restarts":1,"service":"harvester","state":"running","uptime_s":11988},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.7,"restarts":9,"service":"lab-api","state":"running","uptime_s":5243},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.9,"restarts":9,"service":"lab-sync","state":"running","uptime_s":5244},{"commit":null,"cpu_pct":370.31,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2069.5,"restarts":9,"service":"research","state":"running","uptime_s":5157},{"commit":"a21d6984b525","cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.3,"restarts":0,"service":"trader","state":"running","uptime_s":55555}],"cron":{"lab_ops":{"at":"2026-10-16T02:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T02:40:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-16T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":31,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T02:44:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2b684320d5f1","bundle_pending":null,"lab_bundle":"2b684320d5f1","last_ok":"2026-10-16T02:43:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
