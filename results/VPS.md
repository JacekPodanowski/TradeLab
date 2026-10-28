# VPS · 2026-10-28 14:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 21m · restarts 14 · CPU 0.0% · mem 56 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 22m · restarts 49 · CPU 0.4% · mem 105 MiB of 256 MiB (41%)
- **db** running (healthy) · up 9d 22h · restarts 0 · CPU 9.8% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 4h 2m · restarts 3 · CPU 14.2% · mem 559 MiB of 1152 MiB (49%)
- **lab-api** running (healthy) · up 4h 22m · restarts 14 · CPU 0.3% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 4h 23m · restarts 14 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 4h 22m · restarts 14 · CPU 113.6% · mem 2880 MiB of 4096 MiB (70%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 8.8% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.9 of 95.8 GB used

## Checkout
- main @ 2524c83 (code 28893fa) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-28 14:42 UTC (0m ago) · HEAD last moved 10-28 14:32 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 14:42 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-28 14:40 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-28 14:07 UTC (36m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 14:42 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 37d3f96866b7 · Lab 37d3f96866b7 · the same

## Research
- ON (default: default on) · queue 41 task(s), about 0.0 h · status 10-28 14:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T14:43:04+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"28893fa","commit":"2524c83","head_moved":"2026-10-28T14:32:14+00:00","last_fetch":"2026-10-28T14:42:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":56.5,"restarts":14,"service":"analyzer","state":"running","uptime_s":15713},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":857860},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.6,"restarts":49,"service":"dashboard","state":"running","uptime_s":15762},{"commit":null,"cpu_pct":9.79,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.4,"restarts":0,"service":"db","state":"running","uptime_s":857860},{"commit":null,"cpu_pct":14.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":558.9,"restarts":3,"service":"harvester","state":"running","uptime_s":14554},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.6,"restarts":14,"service":"lab-api","state":"running","uptime_s":15745},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.6,"restarts":14,"service":"lab-sync","state":"running","uptime_s":15793},{"commit":null,"cpu_pct":113.62,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2879.5,"restarts":14,"service":"research","state":"running","uptime_s":15761},{"commit":"efc9857b8379","cpu_pct":8.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.8,"restarts":0,"service":"trader","state":"running","uptime_s":177326}],"cron":{"lab_ops":{"at":"2026-10-28T14:42:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-28T14:40:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-28T14:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":41,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T14:42:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"37d3f96866b7","bundle_pending":null,"lab_bundle":"37d3f96866b7","last_ok":"2026-10-28T14:42:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
