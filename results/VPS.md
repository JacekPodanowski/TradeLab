# VPS · 2026-10-28 00:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 52m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 7h · restarts 0 · CPU 11.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 53m · restarts 44 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 7h · restarts 0 · CPU 0.0% · mem 52 MiB of 128 MiB (41%)
- **harvester** running · up 7m · restarts 3 · CPU 80.2% · mem 486 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 53m · restarts 9 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 54m · restarts 9 · CPU 73.7% · mem 158 MiB of 256 MiB (62%)
- **research** running · up 53m · restarts 9 · CPU 128.9% · mem 1260 MiB of 4096 MiB (31%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 7.7% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 84be2e9 (code 5b1d600) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 00:07 UTC (0m ago) · HEAD last moved 10-28 00:00 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 00:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 00:05 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-27 23:07 UTC (1h 0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 00:06 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 25ceb6e4b982 · Lab 25ceb6e4b982 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 00:05 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T00:07:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5b1d600","commit":"84be2e9","head_moved":"2026-10-28T00:00:20+00:00","last_fetch":"2026-10-28T00:07:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.1,"restarts":9,"service":"analyzer","state":"running","uptime_s":3164},{"commit":null,"cpu_pct":11.48,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":805300},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":44,"service":"dashboard","state":"running","uptime_s":3225},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":52.0,"restarts":0,"service":"db","state":"running","uptime_s":805300},{"commit":null,"cpu_pct":80.17,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":485.7,"restarts":3,"service":"harvester","state":"running","uptime_s":450},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":3221},{"commit":null,"cpu_pct":73.69,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":158.0,"restarts":9,"service":"lab-sync","state":"running","uptime_s":3240},{"commit":null,"cpu_pct":128.89,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1260.5,"restarts":9,"service":"research","state":"running","uptime_s":3232},{"commit":"efc9857b8379","cpu_pct":7.73,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.7,"restarts":0,"service":"trader","state":"running","uptime_s":124766}],"cron":{"lab_ops":{"at":"2026-10-28T00:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T00:05:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-27T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T00:05:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"25ceb6e4b982","bundle_pending":null,"lab_bundle":"25ceb6e4b982","last_ok":"2026-10-28T00:06:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
