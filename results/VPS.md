# VPS · 2026-11-01 02:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 24m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 25m · restarts 51 · CPU 8.0% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 10h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 3h 33m · restarts 11 · CPU 103.5% · mem 428 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 4h 26m · restarts 16 · CPU 3.1% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 4h 26m · restarts 16 · CPU 0.3% · mem 135 MiB of 512 MiB (26%)
- **research** running · up 4h 25m · restarts 16 · CPU 150.6% · mem 1021 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 13h · restarts 0 · CPU 2.1% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.1 of 95.8 GB used

## Checkout
- main @ b6e9ffb (code 00e5eba) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 11-01 02:30 UTC (0m ago) · HEAD last moved 11-01 02:18 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 02:30 UTC (0m ago), exit 0, 2.3 s
- lab_watchdog: last 11-01 02:30 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 11-01 02:07 UTC (24m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 02:30 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader a7ae9276eb0a · Lab a7ae9276eb0a · the same

## Research
- ON (default: default on) · queue 2 task(s), about 0.0 h · status 11-01 02:30 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T02:31:01+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"00e5eba","commit":"b6e9ffb","head_moved":"2026-11-01T02:18:07+00:00","last_fetch":"2026-11-01T02:30:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":15887},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1159538},{"commit":null,"cpu_pct":7.97,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.5,"restarts":51,"service":"dashboard","state":"running","uptime_s":15931},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":1159538},{"commit":null,"cpu_pct":103.55,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":428.3,"restarts":11,"service":"harvester","state":"running","uptime_s":12825},{"commit":null,"cpu_pct":3.1,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.1,"restarts":16,"service":"lab-api","state":"running","uptime_s":15971},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":135.1,"restarts":16,"service":"lab-sync","state":"running","uptime_s":15983},{"commit":null,"cpu_pct":150.61,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1021.0,"restarts":16,"service":"research","state":"running","uptime_s":15953},{"commit":"efc9857b8379","cpu_pct":2.08,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.7,"restarts":0,"service":"trader","state":"running","uptime_s":479004}],"cron":{"lab_ops":{"at":"2026-11-01T02:30:04+00:00","exit":0,"seconds":2.3},"lab_watchdog":{"at":"2026-11-01T02:30:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-11-01T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.1},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":2,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T02:30:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a7ae9276eb0a","bundle_pending":null,"lab_bundle":"a7ae9276eb0a","last_ok":"2026-11-01T02:30:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
