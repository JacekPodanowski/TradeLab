# VPS · 2026-10-30 17:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 19h · restarts 50 · CPU 0.3% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 1h · restarts 0 · CPU 45.4% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 25m · restarts 21 · CPU 11.2% · mem 401 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 19h · restarts 15 · CPU 0.3% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 207 MiB of 320 MiB (65%)
- **research** running · up 1d 19h · restarts 15 · CPU 0.2% · mem 846 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4d 4h · restarts 0 · CPU 15.6% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ 8fd1f54 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 17:33 UTC (0m ago) · HEAD last moved 10-30 17:22 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 17:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 17:30 UTC (3m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-30 17:07 UTC (26m ago), exit 0, 5.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 17:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 17:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T17:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"8fd1f54","head_moved":"2026-10-30T17:22:32+00:00","last_fetch":"2026-10-30T17:33:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":180.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":155752},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1040919},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":155928},{"commit":null,"cpu_pct":45.41,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.6,"restarts":0,"service":"db","state":"running","uptime_s":1040919},{"commit":null,"cpu_pct":11.24,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":401.0,"restarts":21,"service":"harvester","state":"running","uptime_s":1516},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":155966},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":206.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":155981},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":846.1,"restarts":15,"service":"research","state":"running","uptime_s":155927},{"commit":"efc9857b8379","cpu_pct":15.6,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.3,"restarts":0,"service":"trader","state":"running","uptime_s":360385}],"cron":{"lab_ops":{"at":"2026-10-30T17:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T17:30:06+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-30T17:07:07+00:00","exit":0,"seconds":5.4}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T17:33:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T17:33:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
