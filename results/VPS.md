# VPS · 2026-10-28 00:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 14m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 15m · restarts 44 · CPU 0.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 29m · restarts 3 · CPU 0.0% · mem 140 MiB of 1152 MiB (12%)
- **lab-api** running (healthy) · up 1h 15m · restarts 9 · CPU 1.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 16m · restarts 9 · CPU 71.7% · mem 150 MiB of 256 MiB (59%)
- **research** running · up 1h 15m · restarts 9 · CPU 0.1% · mem 609 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 5.6% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ e2b8afb (code 5b1d600) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-28 00:29 UTC (-1m ago) · HEAD last moved 10-28 00:15 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 00:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 00:25 UTC (4m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-28 00:07 UTC (21m ago), exit 0, 6.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 00:29 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 014b87d52bff · Lab 5edaa539c1dc · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 00:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T00:29:05+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"5b1d600","commit":"e2b8afb","head_moved":"2026-10-28T00:15:17+00:00","last_fetch":"2026-10-28T00:29:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":4485},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":806621},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":44,"service":"dashboard","state":"running","uptime_s":4545},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":806621},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":139.6,"restarts":3,"service":"harvester","state":"running","uptime_s":1771},{"commit":null,"cpu_pct":1.64,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":4542},{"commit":null,"cpu_pct":71.7,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":150.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":4561},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":608.6,"restarts":9,"service":"research","state":"running","uptime_s":4553},{"commit":"efc9857b8379","cpu_pct":5.62,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.7,"restarts":0,"service":"trader","state":"running","uptime_s":126087}],"cron":{"lab_ops":{"at":"2026-10-28T00:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T00:25:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-28T00:07:08+00:00","exit":0,"seconds":6.7}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T00:28:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"014b87d52bff","bundle_pending":null,"lab_bundle":"5edaa539c1dc","last_ok":"2026-10-28T00:29:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
