# VPS · 2026-10-28 00:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 25m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 8h · restarts 0 · CPU 6.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 26m · restarts 44 · CPU 8.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 40m · restarts 3 · CPU 227.9% · mem 476 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 1h 26m · restarts 9 · CPU 17.0% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 27m · restarts 9 · CPU 0.1% · mem 144 MiB of 256 MiB (56%)
- **research** running · up 1h 26m · restarts 9 · CPU 0.0% · mem 590 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 5.8% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 7717b77 (code 5b1d600) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-28 00:39 UTC (0m ago) · HEAD last moved 10-28 00:31 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 00:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 00:40 UTC (0m ago), exit 0, 4.8 s
- trader_autodeploy: last 10-28 00:07 UTC (32m ago), exit 0, 6.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 00:39 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 5edaa539c1dc · Lab 32efee46e6ad · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 00:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T00:40:07+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"5b1d600","commit":"7717b77","head_moved":"2026-10-28T00:31:15+00:00","last_fetch":"2026-10-28T00:39:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":5147},{"commit":null,"cpu_pct":6.07,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":807284},{"commit":null,"cpu_pct":8.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":44,"service":"dashboard","state":"running","uptime_s":5208},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":807284},{"commit":null,"cpu_pct":227.89,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":476.1,"restarts":3,"service":"harvester","state":"running","uptime_s":2434},{"commit":null,"cpu_pct":16.98,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":5204},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":143.6,"restarts":9,"service":"lab-sync","state":"running","uptime_s":5223},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":590.2,"restarts":9,"service":"research","state":"running","uptime_s":5215},{"commit":"efc9857b8379","cpu_pct":5.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.0,"restarts":0,"service":"trader","state":"running","uptime_s":126750}],"cron":{"lab_ops":{"at":"2026-10-28T00:39:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T00:40:07+00:00","exit":0,"seconds":4.8},"trader_autodeploy":{"at":"2026-10-28T00:07:08+00:00","exit":0,"seconds":6.7}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T00:39:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5edaa539c1dc","bundle_pending":null,"lab_bundle":"32efee46e6ad","last_ok":"2026-10-28T00:39:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
