# VPS · 2026-10-30 04:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 11h · restarts 0 · CPU 3.8% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 5h · restarts 50 · CPU 0.3% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 11h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 2h 40m · restarts 12 · CPU 4.6% · mem 539 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 1d 5h · restarts 15 · CPU 0.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 5h · restarts 15 · CPU 0.1% · mem 179 MiB of 320 MiB (56%)
- **research** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 792 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 4.8% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.49 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.1 of 95.8 GB used

## Checkout
- main @ 8353967 (code 8e000b2) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-30 04:00 UTC (0m ago) · HEAD last moved 10-30 03:48 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 04:00 UTC (0m ago), exit 0, 0.2 s
- lab_watchdog: last 10-30 04:00 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-30 03:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 04:00 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader b13b1a79f25e · Lab b13b1a79f25e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 04:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T04:01:01+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"8e000b2","commit":"8353967","head_moved":"2026-10-30T03:48:00+00:00","last_fetch":"2026-10-30T04:00:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.9,"restarts":15,"service":"analyzer","state":"running","uptime_s":106970},{"commit":null,"cpu_pct":3.83,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":992138},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":107147},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.2,"restarts":0,"service":"db","state":"running","uptime_s":992138},{"commit":null,"cpu_pct":4.63,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":539.4,"restarts":12,"service":"harvester","state":"running","uptime_s":9622},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":107185},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":179.3,"restarts":15,"service":"lab-sync","state":"running","uptime_s":107200},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":791.8,"restarts":15,"service":"research","state":"running","uptime_s":107146},{"commit":"efc9857b8379","cpu_pct":4.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.8,"restarts":0,"service":"trader","state":"running","uptime_s":311604}],"cron":{"lab_ops":{"at":"2026-10-30T04:00:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-30T04:00:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-30T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.49,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T04:00:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b13b1a79f25e","bundle_pending":null,"lab_bundle":"b13b1a79f25e","last_ok":"2026-10-30T04:00:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
