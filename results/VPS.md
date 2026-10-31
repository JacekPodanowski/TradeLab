# VPS · 2026-10-31 02:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 4h · restarts 15 · CPU 0.0% · mem 203 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 4h · restarts 50 · CPU 0.2% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 10h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 1h 18m · restarts 26 · CPU 6.9% · mem 449 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 2d 4h · restarts 15 · CPU 0.2% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 4h · restarts 15 · CPU 0.0% · mem 221 MiB of 384 MiB (58%)
- **research** running · up 2d 4h · restarts 15 · CPU 23.6% · mem 802 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 4d 13h · restarts 0 · CPU 1.8% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.4 of 95.8 GB used

## Checkout
- main @ ace4374 (code 8e000b2) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-31 02:43 UTC (0m ago) · HEAD last moved 10-31 02:32 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 02:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 02:40 UTC (3m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-31 02:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 02:43 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 02:44 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T02:44:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"8e000b2","commit":"ace4374","head_moved":"2026-10-31T02:32:51+00:00","last_fetch":"2026-10-31T02:43:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":203.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":188751},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1073918},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.4,"restarts":50,"service":"dashboard","state":"running","uptime_s":188927},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.9,"restarts":0,"service":"db","state":"running","uptime_s":1073918},{"commit":null,"cpu_pct":6.93,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":448.6,"restarts":26,"service":"harvester","state":"running","uptime_s":4726},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.3,"restarts":15,"service":"lab-api","state":"running","uptime_s":188966},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":220.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":188980},{"commit":null,"cpu_pct":23.59,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":802.5,"restarts":15,"service":"research","state":"running","uptime_s":188926},{"commit":"efc9857b8379","cpu_pct":1.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":393384}],"cron":{"lab_ops":{"at":"2026-10-31T02:43:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T02:40:05+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-31T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T02:44:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-31T02:43:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
