# VPS · 2026-10-30 04:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 6h · restarts 15 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 6h · restarts 50 · CPU 1.0% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 12h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 3h 13m · restarts 12 · CPU 3.5% · mem 490 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 1d 6h · restarts 15 · CPU 0.3% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 6h · restarts 15 · CPU 0.0% · mem 191 MiB of 320 MiB (60%)
- **research** running · up 1d 6h · restarts 15 · CPU 0.0% · mem 799 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 3.1% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.5 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.1 of 95.8 GB used

## Checkout
- main @ 308f0a4 (code 8e000b2) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-30 04:33 UTC (0m ago) · HEAD last moved 10-30 04:19 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 04:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 04:30 UTC (3m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-30 04:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 04:33 UTC (0m ago)) · broker connected · 13 position(s), 0 order(s)
- bundle: Trader b13b1a79f25e · Lab b13b1a79f25e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 04:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T04:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"8e000b2","commit":"308f0a4","head_moved":"2026-10-30T04:19:29+00:00","last_fetch":"2026-10-30T04:33:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":108951},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":994119},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":109127},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.9,"restarts":0,"service":"db","state":"running","uptime_s":994119},{"commit":null,"cpu_pct":3.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":490.2,"restarts":12,"service":"harvester","state":"running","uptime_s":11603},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":109166},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":190.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":109180},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":799.4,"restarts":15,"service":"research","state":"running","uptime_s":109126},{"commit":"efc9857b8379","cpu_pct":3.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.9,"restarts":0,"service":"trader","state":"running","uptime_s":313585}],"cron":{"lab_ops":{"at":"2026-10-30T04:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T04:30:05+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-30T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.5,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T04:34:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b13b1a79f25e","bundle_pending":null,"lab_bundle":"b13b1a79f25e","last_ok":"2026-10-30T04:33:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":13,"role":"primary"}}
```
