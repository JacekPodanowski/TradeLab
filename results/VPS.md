# VPS · 2026-10-29 03:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 14m · restarts 15 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 11h · restarts 0 · CPU 3.3% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 17m · restarts 50 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 10d 11h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 1h 22m · restarts 11 · CPU 5.7% · mem 444 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 5h 18m · restarts 15 · CPU 0.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 5h 18m · restarts 15 · CPU 0.0% · mem 129 MiB of 320 MiB (40%)
- **research** running · up 5h 17m · restarts 15 · CPU 104.3% · mem 682 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 2d 14h · restarts 0 · CPU 5.2% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.7 of 95.8 GB used

## Checkout
- main @ bcc927d (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-29 03:32 UTC (0m ago) · HEAD last moved 10-29 03:27 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 03:32 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-29 03:30 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-29 03:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 03:32 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 03:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T03:33:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"bcc927d","head_moved":"2026-10-29T03:27:20+00:00","last_fetch":"2026-10-29T03:32:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":18892},{"commit":null,"cpu_pct":3.31,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":904060},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":19069},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.8,"restarts":0,"service":"db","state":"running","uptime_s":904060},{"commit":null,"cpu_pct":5.69,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":444.3,"restarts":11,"service":"harvester","state":"running","uptime_s":4928},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":19107},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":129.3,"restarts":15,"service":"lab-sync","state":"running","uptime_s":19122},{"commit":null,"cpu_pct":104.34,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":682.3,"restarts":15,"service":"research","state":"running","uptime_s":19068},{"commit":"efc9857b8379","cpu_pct":5.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.3,"restarts":0,"service":"trader","state":"running","uptime_s":223526}],"cron":{"lab_ops":{"at":"2026-10-29T03:32:02+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-29T03:30:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-29T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T03:32:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-29T03:32:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
