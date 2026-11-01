# VPS · 2026-11-01 03:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 40m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 41m · restarts 51 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 4h 49m · restarts 11 · CPU 2.5% · mem 477 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 5h 42m · restarts 16 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 5h 42m · restarts 16 · CPU 0.0% · mem 158 MiB of 512 MiB (31%)
- **research** running · up 5h 41m · restarts 16 · CPU 0.0% · mem 692 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 5d 14h · restarts 0 · CPU 1.1% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.1 of 95.8 GB used

## Checkout
- main @ cc05470 (code 00e5eba) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-01 03:46 UTC (0m ago) · HEAD last moved 11-01 03:36 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 03:46 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 03:45 UTC (1m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-01 03:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 03:46 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader eff4916e2c06 · Lab eff4916e2c06 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 03:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T03:47:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"00e5eba","commit":"cc05470","head_moved":"2026-11-01T03:36:38+00:00","last_fetch":"2026-11-01T03:46:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.4,"restarts":16,"service":"analyzer","state":"running","uptime_s":20449},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1164100},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.7,"restarts":51,"service":"dashboard","state":"running","uptime_s":20493},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.6,"restarts":0,"service":"db","state":"running","uptime_s":1164100},{"commit":null,"cpu_pct":2.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":477.4,"restarts":11,"service":"harvester","state":"running","uptime_s":17387},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":16,"service":"lab-api","state":"running","uptime_s":20533},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":158.0,"restarts":16,"service":"lab-sync","state":"running","uptime_s":20545},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":692.0,"restarts":16,"service":"research","state":"running","uptime_s":20515},{"commit":"efc9857b8379","cpu_pct":1.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.6,"restarts":0,"service":"trader","state":"running","uptime_s":483566}],"cron":{"lab_ops":{"at":"2026-11-01T03:46:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T03:45:05+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-01T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T03:46:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"eff4916e2c06","bundle_pending":null,"lab_bundle":"eff4916e2c06","last_ok":"2026-11-01T03:46:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
