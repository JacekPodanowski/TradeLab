# VPS · 2026-10-28 01:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 42m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 9h · restarts 0 · CPU 6.7% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 43m · restarts 44 · CPU 0.6% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 9h · restarts 0 · CPU 0.4% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 1m · restarts 4 · CPU 5.2% · mem 406 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 2h 43m · restarts 9 · CPU 0.7% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 43m · restarts 9 · CPU 2.1% · mem 179 MiB of 256 MiB (70%)
- **research** running · up 2h 43m · restarts 9 · CPU 223.6% · mem 3050 MiB of 4096 MiB (74%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 5.2% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.7 of 95.8 GB used

## Checkout
- main @ 49b6570 (code 5b1d600) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 01:56 UTC (0m ago) · HEAD last moved 10-28 01:50 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 01:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 01:55 UTC (1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-28 01:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 01:56 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 162 task(s), about 0.1 h · status 10-28 01:57 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T01:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5b1d600","commit":"49b6570","head_moved":"2026-10-28T01:50:21+00:00","last_fetch":"2026-10-28T01:56:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":9762},{"commit":null,"cpu_pct":6.69,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":811899},{"commit":null,"cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":44,"service":"dashboard","state":"running","uptime_s":9823},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":811899},{"commit":null,"cpu_pct":5.18,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":405.9,"restarts":4,"service":"harvester","state":"running","uptime_s":87},{"commit":null,"cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":9,"service":"lab-api","state":"running","uptime_s":9819},{"commit":null,"cpu_pct":2.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":179.1,"restarts":9,"service":"lab-sync","state":"running","uptime_s":9838},{"commit":null,"cpu_pct":223.58,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":3049.5,"restarts":9,"service":"research","state":"running","uptime_s":9830},{"commit":"efc9857b8379","cpu_pct":5.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.8,"restarts":0,"service":"trader","state":"running","uptime_s":131365}],"cron":{"lab_ops":{"at":"2026-10-28T01:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T01:55:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-28T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":162,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T01:57:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T01:56:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
