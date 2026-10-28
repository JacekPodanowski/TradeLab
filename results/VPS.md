# VPS · 2026-10-28 10:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 14 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9m · restarts 49 · CPU 0.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 18h · restarts 0 · CPU 6.6% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 30m · restarts 2 · CPU 7.7% · mem 512 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 9m · restarts 14 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 14 · CPU 0.0% · mem 92 MiB of 256 MiB (36%)
- **research** running · up 9m · restarts 14 · CPU 72.6% · mem 1060 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 21h · restarts 0 · CPU 103.3% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.3 of 95.8 GB used

## Checkout
- main @ 8c0c868 (code 28893fa) · behind main 0 (as of the last fetch) · 18 changed tracked file(s)
- last fetch 10-28 10:29 UTC (0m ago) · HEAD last moved 10-28 10:19 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 10:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 10:30 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-28 10:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 10:29 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 257 task(s), about 0.0 h · status 10-28 10:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T10:30:03+00:00","checkout":{"behind":0,"branch":"main","changed":18,"code_commit":"28893fa","commit":"8c0c868","head_moved":"2026-10-28T10:19:59+00:00","last_fetch":"2026-10-28T10:29:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":14,"service":"analyzer","state":"running","uptime_s":533},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":842680},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.1,"restarts":49,"service":"dashboard","state":"running","uptime_s":582},{"commit":null,"cpu_pct":6.57,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.5,"restarts":0,"service":"db","state":"running","uptime_s":842680},{"commit":null,"cpu_pct":7.67,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":512.4,"restarts":2,"service":"harvester","state":"running","uptime_s":1841},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":14,"service":"lab-api","state":"running","uptime_s":565},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.5,"restarts":14,"service":"lab-sync","state":"running","uptime_s":613},{"commit":null,"cpu_pct":72.57,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1059.8,"restarts":14,"service":"research","state":"running","uptime_s":581},{"commit":"efc9857b8379","cpu_pct":103.34,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.5,"restarts":0,"service":"trader","state":"running","uptime_s":162146}],"cron":{"lab_ops":{"at":"2026-10-28T10:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T10:30:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-28T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":257,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T10:29:19+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T10:29:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
