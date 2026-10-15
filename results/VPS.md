# VPS · 2026-10-15 01:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 83 · CPU 18.6% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **db** running (healthy) · up 3d 5h · restarts 0 · CPU 0.0% · mem 19 MiB of 320 MiB (6%)
- **harvester** running · up 2h 46m · restarts 0 · CPU 12.8% · mem 535 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 43m · restarts 29 · CPU 0.5% · mem 15 MiB of 256 MiB (6%)
- **lab-sync** running · up 43m · restarts 35 · CPU 0.0% · mem 42 MiB of 256 MiB (16%)
- **research** running · up 32m · restarts 36 · CPU 120.5% · mem 2173 MiB of 5632 MiB (39%)
- **trader** running (healthy) · up 22h 1m · restarts 0 · CPU 5.6% · mem 52 MiB of 256 MiB (20%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 023a37c (code 9d018da) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-15 01:09 UTC (0m ago) · HEAD last moved 10-15 00:58 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 9d018da · dashboard 7d3ab9f · lab-api 9d018da · lab-sync 9d018da · research 9d018da · trader a21d698 · main's code 9d018da

## Cron
- lab_ops: last 10-15 01:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 01:10 UTC (-1m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-15 01:07 UTC (2m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 01:09 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 4295a98c7de3 · Lab 4295a98c7de3 · the same

## Research
- ON (default: default on) · queue 148 task(s), about 0.0 h · status 10-15 01:10 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T01:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"9d018da","commit":"023a37c","head_moved":"2026-10-15T00:58:15+00:00","last_fetch":"2026-10-15T01:09:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"9d018da","dashboard":"7d3ab9f","lab-api":"9d018da","lab-sync":"9d018da","research":"9d018da","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":18.57,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":83,"service":"analyzer","state":"running","uptime_s":142},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":366733},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":19.0,"restarts":0,"service":"db","state":"running","uptime_s":280719},{"commit":null,"cpu_pct":12.79,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":534.6,"restarts":0,"service":"harvester","state":"running","uptime_s":10011},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.8,"restarts":29,"service":"lab-api","state":"running","uptime_s":2589},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":42.2,"restarts":35,"service":"lab-sync","state":"running","uptime_s":2603},{"commit":null,"cpu_pct":120.53,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2172.9,"restarts":36,"service":"research","state":"running","uptime_s":1967},{"commit":"a21d6984b525","cpu_pct":5.64,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":52.0,"restarts":0,"service":"trader","state":"running","uptime_s":79301}],"cron":{"lab_ops":{"at":"2026-10-15T01:09:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T01:10:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-15T01:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":148,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T01:10:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4295a98c7de3","bundle_pending":null,"lab_bundle":"4295a98c7de3","last_ok":"2026-10-15T01:09:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
