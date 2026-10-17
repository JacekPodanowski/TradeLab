# VPS · 2026-10-17 07:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 40m · restarts 6 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 38m · restarts 3 · CPU 2.6% · mem 394 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 43m · restarts 6 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 6 · CPU 0.0% · mem 83 MiB of 256 MiB (33%)
- **research** running · up 41m · restarts 6 · CPU 94.2% · mem 2948 MiB of 4608 MiB (64%)
- **trader** running (healthy) · up 19h 27m · restarts 0 · CPU 0.3% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ e62ded5 (code eae3e96) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 07:05 UTC (0m ago) · HEAD last moved 10-17 06:54 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 07:05 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-17 07:05 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-17 06:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 07:05 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 609 task(s), about 0.3 h · status 10-17 07:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T07:06:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"eae3e96","commit":"e62ded5","head_moved":"2026-10-17T06:54:19+00:00","last_fetch":"2026-10-17T07:05:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":6,"service":"analyzer","state":"running","uptime_s":2413},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":560892},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":0,"service":"db","state":"running","uptime_s":474879},{"commit":null,"cpu_pct":2.61,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":394.5,"restarts":3,"service":"harvester","state":"running","uptime_s":2280},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":6,"service":"lab-api","state":"running","uptime_s":2584},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":83.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":2586},{"commit":null,"cpu_pct":94.16,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2948.1,"restarts":6,"service":"research","state":"running","uptime_s":2512},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":196.9,"restarts":0,"service":"trader","state":"running","uptime_s":70037}],"cron":{"lab_ops":{"at":"2026-10-17T07:05:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-17T07:05:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-17T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.3,"queue_tasks":609,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T07:05:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T07:05:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
