# VPS · 2026-10-30 05:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 7h · restarts 15 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 7h · restarts 50 · CPU 0.3% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 11d 13h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 4h 8m · restarts 12 · CPU 3.5% · mem 465 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 7h · restarts 15 · CPU 0.3% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 7h · restarts 15 · CPU 0.0% · mem 180 MiB of 320 MiB (56%)
- **research** running · up 1d 7h · restarts 15 · CPU 102.4% · mem 1128 MiB of 4096 MiB (28%)
- **trader** running (healthy) · up 3d 16h · restarts 0 · CPU 4.4% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.5 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.2 of 95.8 GB used

## Checkout
- main @ 6583be7 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 05:28 UTC (0m ago) · HEAD last moved 10-30 05:22 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 05:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 05:25 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-30 05:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 05:28 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 05:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T05:29:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"6583be7","head_moved":"2026-10-30T05:22:43+00:00","last_fetch":"2026-10-30T05:28:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":112250},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":997418},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":112427},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.9,"restarts":0,"service":"db","state":"running","uptime_s":997418},{"commit":null,"cpu_pct":3.54,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":465.3,"restarts":12,"service":"harvester","state":"running","uptime_s":14902},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":112465},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":179.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":112480},{"commit":null,"cpu_pct":102.38,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1128.4,"restarts":15,"service":"research","state":"running","uptime_s":112426},{"commit":"efc9857b8379","cpu_pct":4.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":189.4,"restarts":0,"service":"trader","state":"running","uptime_s":316884}],"cron":{"lab_ops":{"at":"2026-10-30T05:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T05:25:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-30T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.5,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T05:28:21+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T05:28:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
