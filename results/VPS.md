# VPS · 2026-10-31 08:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 10h · restarts 15 · CPU 0.0% · mem 203 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 16h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 2d 10h · restarts 50 · CPU 1.0% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 16h · restarts 0 · CPU 6.0% · mem 21 MiB of 128 MiB (17%)
- **harvester** running · up 6m · restarts 2 · CPU 7.9% · mem 512 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2d 10h · restarts 15 · CPU 0.8% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 10h · restarts 15 · CPU 0.0% · mem 206 MiB of 384 MiB (54%)
- **research** running · up 2d 10h · restarts 15 · CPU 123.9% · mem 2922 MiB of 4096 MiB (71%)
- **trader** running (healthy) · up 4d 19h · restarts 0 · CPU 105.7% · mem 73 MiB of 512 MiB (14%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.7 of 95.8 GB used

## Checkout
- main @ 8502966 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-31 08:44 UTC (0m ago) · HEAD last moved 10-31 08:33 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 08:44 UTC (1m ago), exit 0, 0.8 s
- lab_watchdog: last 10-31 08:45 UTC (0m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-31 08:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 08:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5584407e6909 · Lab 5584407e6909 · the same

## Research
- ON (default: default on) · queue 183 task(s), about 0.0 h · status 10-31 08:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T08:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"8502966","head_moved":"2026-10-31T08:33:06+00:00","last_fetch":"2026-10-31T08:44:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":203.1,"restarts":15,"service":"analyzer","state":"running","uptime_s":210411},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1095579},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":210588},{"commit":null,"cpu_pct":5.98,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":21.4,"restarts":0,"service":"db","state":"running","uptime_s":1095579},{"commit":null,"cpu_pct":7.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":512.2,"restarts":2,"service":"harvester","state":"running","uptime_s":393},{"commit":null,"cpu_pct":0.79,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":210626},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":206.3,"restarts":15,"service":"lab-sync","state":"running","uptime_s":210641},{"commit":null,"cpu_pct":123.91,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2921.5,"restarts":15,"service":"research","state":"running","uptime_s":210587},{"commit":"efc9857b8379","cpu_pct":105.71,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":73.4,"restarts":0,"service":"trader","state":"running","uptime_s":415045}],"cron":{"lab_ops":{"at":"2026-10-31T08:44:02+00:00","exit":0,"seconds":0.8},"lab_watchdog":{"at":"2026-10-31T08:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-31T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":183,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T08:44:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5584407e6909","bundle_pending":null,"lab_bundle":"5584407e6909","last_ok":"2026-10-31T08:44:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
