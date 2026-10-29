# VPS · 2026-10-29 00:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 56m · restarts 15 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 59m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 7h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 1h 4m · restarts 9 · CPU 3.0% · mem 445 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 2h 0m · restarts 15 · CPU 0.2% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 2h 0m · restarts 15 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 1h 59m · restarts 15 · CPU 102.2% · mem 442 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 2d 10h · restarts 0 · CPU 14.1% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 37.6 of 95.8 GB used

## Checkout
- main @ 0d6e5f8 (code 8e000b2) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-29 00:14 UTC (0m ago) · HEAD last moved 10-29 00:03 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 00:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 00:15 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-29 00:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 00:14 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 00:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T00:15:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"8e000b2","commit":"0d6e5f8","head_moved":"2026-10-29T00:03:59+00:00","last_fetch":"2026-10-29T00:14:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":7012},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":892179},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":50,"service":"dashboard","state":"running","uptime_s":7188},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.2,"restarts":0,"service":"db","state":"running","uptime_s":892179},{"commit":null,"cpu_pct":3.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":444.7,"restarts":9,"service":"harvester","state":"running","uptime_s":3869},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":7227},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":7241},{"commit":null,"cpu_pct":102.18,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":441.6,"restarts":15,"service":"research","state":"running","uptime_s":7187},{"commit":"efc9857b8379","cpu_pct":14.14,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":211645}],"cron":{"lab_ops":{"at":"2026-10-29T00:14:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T00:15:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-29T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":37.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T00:14:33+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T00:14:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
