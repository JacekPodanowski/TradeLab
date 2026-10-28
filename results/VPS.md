# VPS · 2026-10-28 01:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 31m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 9h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 32m · restarts 44 · CPU 0.6% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 9h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 1h 46m · restarts 3 · CPU 2.7% · mem 504 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2h 32m · restarts 9 · CPU 1.7% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 32m · restarts 9 · CPU 36.3% · mem 182 MiB of 256 MiB (71%)
- **research** running · up 2h 32m · restarts 9 · CPU 117.5% · mem 1850 MiB of 4096 MiB (45%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 7.4% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.7 of 95.8 GB used

## Checkout
- main @ e694036 (code 5b1d600) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-28 01:45 UTC (0m ago) · HEAD last moved 10-28 01:34 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 01:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 01:45 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-28 01:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 01:46 UTC (-1m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 216 task(s), about 0.1 h · status 10-28 01:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T01:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"5b1d600","commit":"e694036","head_moved":"2026-10-28T01:34:36+00:00","last_fetch":"2026-10-28T01:45:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":9103},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":811240},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":44,"service":"dashboard","state":"running","uptime_s":9164},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":811240},{"commit":null,"cpu_pct":2.66,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":504.2,"restarts":3,"service":"harvester","state":"running","uptime_s":6390},{"commit":null,"cpu_pct":1.69,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":9,"service":"lab-api","state":"running","uptime_s":9160},{"commit":null,"cpu_pct":36.3,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":182.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":9179},{"commit":null,"cpu_pct":117.51,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1850.4,"restarts":9,"service":"research","state":"running","uptime_s":9171},{"commit":"efc9857b8379","cpu_pct":7.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.8,"restarts":0,"service":"trader","state":"running","uptime_s":130706}],"cron":{"lab_ops":{"at":"2026-10-28T01:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T01:45:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-28T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":216,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T01:45:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T01:46:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
