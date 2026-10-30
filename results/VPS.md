# VPS · 2026-10-30 02:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 168 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 9h · restarts 0 · CPU 7.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 4h · restarts 50 · CPU 0.2% · mem 59 MiB of 256 MiB (23%)
- **db** running (healthy) · up 11d 9h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 1h 1m · restarts 12 · CPU 41.2% · mem 544 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 1d 4h · restarts 15 · CPU 0.4% · mem 55 MiB of 192 MiB (29%)
- **lab-sync** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 171 MiB of 320 MiB (54%)
- **research** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 646 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 12h · restarts 0 · CPU 5.6% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.0 of 95.8 GB used

## Checkout
- main @ 2c89c1c (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 02:21 UTC (0m ago) · HEAD last moved 10-30 02:13 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 02:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 02:20 UTC (1m ago), exit 0, 5.8 s
- trader_autodeploy: last 10-30 02:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 02:21 UTC (0m ago)) · broker connected · 18 position(s), 0 order(s)
- bundle: Trader 9fd2ebdc6958 · Lab 9fd2ebdc6958 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 02:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T02:22:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"2c89c1c","head_moved":"2026-10-30T02:13:01+00:00","last_fetch":"2026-10-30T02:21:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":168.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":101030},{"commit":null,"cpu_pct":7.42,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":986198},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":101207},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":986198},{"commit":null,"cpu_pct":41.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":544.4,"restarts":12,"service":"harvester","state":"running","uptime_s":3682},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":55.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":101245},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":171.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":101260},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":646.0,"restarts":15,"service":"research","state":"running","uptime_s":101206},{"commit":"efc9857b8379","cpu_pct":5.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.5,"restarts":0,"service":"trader","state":"running","uptime_s":305664}],"cron":{"lab_ops":{"at":"2026-10-30T02:21:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T02:20:07+00:00","exit":0,"seconds":5.8},"trader_autodeploy":{"at":"2026-10-30T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T02:21:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9fd2ebdc6958","bundle_pending":null,"lab_bundle":"9fd2ebdc6958","last_ok":"2026-10-30T02:21:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":18,"role":"primary"}}
```
