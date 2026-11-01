# VPS · 2026-11-01 08:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 9m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 10m · restarts 51 · CPU 0.7% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 15h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 24m · restarts 13 · CPU 5.2% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 10h 11m · restarts 16 · CPU 41.8% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10h 11m · restarts 16 · CPU 0.0% · mem 143 MiB of 512 MiB (28%)
- **research** running · up 10h 10m · restarts 16 · CPU 101.8% · mem 1076 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 5d 18h · restarts 0 · CPU 4.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ 7c009f8 (code 00e5eba) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-01 08:15 UTC (0m ago) · HEAD last moved 11-01 08:12 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 08:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 08:15 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 11-01 08:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 08:15 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62feeeb368d · Lab b62feeeb368d · the same

## Research
- ON (default: default on) · queue 10 task(s), about 0.0 h · status 11-01 08:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T08:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"00e5eba","commit":"7c009f8","head_moved":"2026-11-01T08:12:20+00:00","last_fetch":"2026-11-01T08:15:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.8,"restarts":16,"service":"analyzer","state":"running","uptime_s":36589},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1180239},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.1,"restarts":51,"service":"dashboard","state":"running","uptime_s":36633},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":32.1,"restarts":0,"service":"db","state":"running","uptime_s":1180239},{"commit":null,"cpu_pct":5.23,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":384.5,"restarts":13,"service":"harvester","state":"running","uptime_s":1489},{"commit":null,"cpu_pct":41.79,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":36673},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":143.3,"restarts":16,"service":"lab-sync","state":"running","uptime_s":36684},{"commit":null,"cpu_pct":101.77,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1076.2,"restarts":16,"service":"research","state":"running","uptime_s":36655},{"commit":"efc9857b8379","cpu_pct":4.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.7,"restarts":0,"service":"trader","state":"running","uptime_s":499705}],"cron":{"lab_ops":{"at":"2026-11-01T08:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T08:15:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-11-01T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":10,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T08:16:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62feeeb368d","bundle_pending":null,"lab_bundle":"b62feeeb368d","last_ok":"2026-11-01T08:15:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
