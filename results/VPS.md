# VPS · 2026-10-28 19:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 45m · restarts 14 · CPU 0.0% · mem 57 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 46m · restarts 49 · CPU 0.8% · mem 100 MiB of 256 MiB (39%)
- **db** running (healthy) · up 10d 2h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 27m · restarts 6 · CPU 3.3% · mem 410 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 8h 46m · restarts 14 · CPU 0.3% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 8h 47m · restarts 14 · CPU 0.1% · mem 188 MiB of 256 MiB (73%)
- **research** running · up 8h 46m · restarts 14 · CPU 106.8% · mem 1448 MiB of 4096 MiB (35%)
- **trader** running (healthy) · up 2d 5h · restarts 0 · CPU 7.9% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.8 of 95.8 GB used

## Checkout
- main @ 94085df (code 28893fa) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-28 19:06 UTC (0m ago) · HEAD last moved 10-28 19:00 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 19:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 19:05 UTC (1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-28 19:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 19:06 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 19:05 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T19:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"28893fa","commit":"94085df","head_moved":"2026-10-28T19:00:30+00:00","last_fetch":"2026-10-28T19:06:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":57.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":31552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":873699},{"commit":null,"cpu_pct":0.76,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":99.9,"restarts":49,"service":"dashboard","state":"running","uptime_s":31601},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.5,"restarts":0,"service":"db","state":"running","uptime_s":873699},{"commit":null,"cpu_pct":3.32,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":410.4,"restarts":6,"service":"harvester","state":"running","uptime_s":1645},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":31584},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":188.1,"restarts":14,"service":"lab-sync","state":"running","uptime_s":31632},{"commit":null,"cpu_pct":106.83,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1447.9,"restarts":14,"service":"research","state":"running","uptime_s":31600},{"commit":"efc9857b8379","cpu_pct":7.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.0,"restarts":0,"service":"trader","state":"running","uptime_s":193165}],"cron":{"lab_ops":{"at":"2026-10-28T19:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T19:05:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-28T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T19:05:21+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T19:06:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
