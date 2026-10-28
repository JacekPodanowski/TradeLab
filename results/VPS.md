# VPS · 2026-10-28 19:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 18m · restarts 14 · CPU 0.0% · mem 57 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 3h · restarts 0 · CPU 15.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 19m · restarts 49 · CPU 0.7% · mem 104 MiB of 256 MiB (41%)
- **db** running (healthy) · up 10d 3h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 1h 0m · restarts 6 · CPU 172.3% · mem 455 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 9h 19m · restarts 14 · CPU 1.1% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 9h 20m · restarts 14 · CPU 0.0% · mem 185 MiB of 256 MiB (72%)
- **research** running · up 9h 19m · restarts 14 · CPU 0.0% · mem 1002 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 6h · restarts 0 · CPU 7.4% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.8 of 95.8 GB used

## Checkout
- main @ cc67166 (code 28893fa) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-28 19:39 UTC (0m ago) · HEAD last moved 10-28 19:32 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 19:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 19:40 UTC (-1m ago), exit 0, 4.1 s
- trader_autodeploy: last 10-28 19:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 19:39 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 19:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T19:40:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"28893fa","commit":"cc67166","head_moved":"2026-10-28T19:32:03+00:00","last_fetch":"2026-10-28T19:39:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":57.3,"restarts":14,"service":"analyzer","state":"running","uptime_s":33534},{"commit":null,"cpu_pct":15.59,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":875681},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.3,"restarts":49,"service":"dashboard","state":"running","uptime_s":33583},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.8,"restarts":0,"service":"db","state":"running","uptime_s":875681},{"commit":null,"cpu_pct":172.35,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":455.0,"restarts":6,"service":"harvester","state":"running","uptime_s":3627},{"commit":null,"cpu_pct":1.12,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":12.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":33566},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":185.3,"restarts":14,"service":"lab-sync","state":"running","uptime_s":33615},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1002.0,"restarts":14,"service":"research","state":"running","uptime_s":33582},{"commit":"efc9857b8379","cpu_pct":7.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":195147}],"cron":{"lab_ops":{"at":"2026-10-28T19:39:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T19:40:06+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-10-28T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T19:39:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T19:39:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
