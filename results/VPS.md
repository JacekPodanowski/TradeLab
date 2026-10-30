# VPS · 2026-10-30 04:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 11h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 5h · restarts 50 · CPU 0.4% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 11h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 2h 51m · restarts 12 · CPU 2.6% · mem 573 MiB of 1152 MiB (50%)
- **lab-api** running (healthy) · up 1d 5h · restarts 15 · CPU 0.7% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 5h · restarts 15 · CPU 0.1% · mem 183 MiB of 320 MiB (57%)
- **research** running · up 1d 5h · restarts 15 · CPU 0.4% · mem 1336 MiB of 4096 MiB (33%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 2.5% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.49 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.1 of 95.8 GB used

## Checkout
- main @ 75e297a (code 8e000b2) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-30 04:11 UTC (0m ago) · HEAD last moved 10-30 04:03 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 04:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 04:10 UTC (1m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-30 04:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 04:11 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader b13b1a79f25e · Lab b13b1a79f25e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 04:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T04:12:03+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"8e000b2","commit":"75e297a","head_moved":"2026-10-30T04:03:43+00:00","last_fetch":"2026-10-30T04:11:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.9,"restarts":15,"service":"analyzer","state":"running","uptime_s":107632},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":992799},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":107808},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.2,"restarts":0,"service":"db","state":"running","uptime_s":992799},{"commit":null,"cpu_pct":2.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":572.6,"restarts":12,"service":"harvester","state":"running","uptime_s":10284},{"commit":null,"cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":107847},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":183.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":107861},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1336.3,"restarts":15,"service":"research","state":"running","uptime_s":107807},{"commit":"efc9857b8379","cpu_pct":2.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.8,"restarts":0,"service":"trader","state":"running","uptime_s":312265}],"cron":{"lab_ops":{"at":"2026-10-30T04:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T04:10:06+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-30T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.49,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T04:11:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b13b1a79f25e","bundle_pending":null,"lab_bundle":"b13b1a79f25e","last_ok":"2026-10-30T04:11:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
