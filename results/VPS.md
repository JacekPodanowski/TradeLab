# VPS · 2026-10-27 11:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 18h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9m · restarts 41 · CPU 0.9% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 18h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 9m · restarts 145 · CPU 3.3% · mem 418 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 9m · restarts 6 · CPU 0.8% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 6 · CPU 0.0% · mem 106 MiB of 256 MiB (42%)
- **research** running · up 6m · restarts 6 · CPU 105.5% · mem 260 MiB of 4096 MiB (6%)
- **trader** running (healthy) · up 21h 40m · restarts 0 · CPU 26.0% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 7fc5d4b (code 632b4f1) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-27 11:07 UTC (0m ago) · HEAD last moved 10-27 11:02 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 632b4f1 · dashboard 632b4f1 · lab-api 632b4f1 · lab-sync 632b4f1 · research 632b4f1 · trader efc9857 · main's code 632b4f1

## Cron
- lab_ops: last 10-27 11:07 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-27 11:05 UTC (2m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-27 11:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 11:07 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 11:01 UTC (6m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T11:08:03+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"632b4f1","commit":"7fc5d4b","head_moved":"2026-10-27T11:02:38+00:00","last_fetch":"2026-10-27T11:07:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"632b4f1","dashboard":"632b4f1","lab-api":"632b4f1","lab-sync":"632b4f1","research":"632b4f1","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":6,"service":"analyzer","state":"running","uptime_s":413},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":758559},{"commit":null,"cpu_pct":0.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":41,"service":"dashboard","state":"running","uptime_s":561},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.5,"restarts":0,"service":"db","state":"running","uptime_s":758559},{"commit":null,"cpu_pct":3.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":418.0,"restarts":145,"service":"harvester","state":"running","uptime_s":571},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":6,"service":"lab-api","state":"running","uptime_s":557},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.4,"restarts":6,"service":"lab-sync","state":"running","uptime_s":607},{"commit":null,"cpu_pct":105.52,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":260.0,"restarts":6,"service":"research","state":"running","uptime_s":391},{"commit":"efc9857b8379","cpu_pct":26.02,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.0,"restarts":0,"service":"trader","state":"running","uptime_s":78025}],"cron":{"lab_ops":{"at":"2026-10-27T11:07:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-27T11:05:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-27T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T11:01:30+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T11:07:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
