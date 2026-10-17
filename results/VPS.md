# VPS · 2026-10-17 22:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 59m · restarts 0 · CPU 0.0% · mem 141 MiB of 1536 MiB (9%)
- **autoheal** running (healthy) · up 7d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 58m · restarts 0 · CPU 0.2% · mem 117 MiB of 256 MiB (46%)
- **db** running (healthy) · up 2h 4m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (22%)
- **harvester** running · up 10m · restarts 1 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 59m · restarts 0 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 59m · restarts 0 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 1h 59m · restarts 0 · CPU 0.1% · mem 222 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 1h 59m · restarts 0 · CPU 0.3% · mem 173 MiB of 256 MiB (68%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 6bdcebf (code 8abf675) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-17 22:52 UTC (-1m ago) · HEAD last moved 10-17 22:42 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8abf675 · dashboard 8abf675 · lab-api 8abf675 · lab-sync 8abf675 · research 8abf675 · trader a21d698 · main's code 8abf675

## Cron
- lab_ops: last 10-17 22:51 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-17 22:50 UTC (1m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-17 22:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 22:52 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 22:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T22:52:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8abf675","commit":"6bdcebf","head_moved":"2026-10-17T22:42:40+00:00","last_fetch":"2026-10-17T22:52:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8abf675","dashboard":"8abf675","lab-api":"8abf675","lab-sync":"8abf675","research":"8abf675","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":140.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":7155},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":617651},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.2,"restarts":0,"service":"dashboard","state":"running","uptime_s":7128},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.6,"restarts":0,"service":"db","state":"running","uptime_s":7445},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.5,"restarts":1,"service":"harvester","state":"running","uptime_s":639},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":7155},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.5,"restarts":0,"service":"lab-sync","state":"running","uptime_s":7155},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":221.7,"restarts":0,"service":"research","state":"running","uptime_s":7155},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":173.4,"restarts":0,"service":"trader","state":"running","uptime_s":7155}],"cron":{"lab_ops":{"at":"2026-10-17T22:51:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-17T22:50:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-17T22:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T22:51:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T22:52:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
