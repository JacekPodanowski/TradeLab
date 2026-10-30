# VPS · 2026-10-30 12:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 19h · restarts 0 · CPU 3.6% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 13h · restarts 50 · CPU 0.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 19h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 22m · restarts 17 · CPU 3.0% · mem 399 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 14h · restarts 15 · CPU 5.0% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 14h · restarts 15 · CPU 0.0% · mem 203 MiB of 320 MiB (63%)
- **research** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 819 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 22h · restarts 0 · CPU 119.3% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 1fa8c90 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 12:14 UTC (0m ago) · HEAD last moved 10-30 12:09 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 12:14 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-30 12:15 UTC (-1m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-30 12:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 12:14 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 12:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T12:15:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"1fa8c90","head_moved":"2026-10-30T12:09:03+00:00","last_fetch":"2026-10-30T12:14:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":178.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":136610},{"commit":null,"cpu_pct":3.6,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1021778},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":136787},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.2,"restarts":0,"service":"db","state":"running","uptime_s":1021778},{"commit":null,"cpu_pct":3.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":398.8,"restarts":17,"service":"harvester","state":"running","uptime_s":1330},{"commit":null,"cpu_pct":4.96,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.3,"restarts":15,"service":"lab-api","state":"running","uptime_s":136825},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":202.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":136840},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":818.8,"restarts":15,"service":"research","state":"running","uptime_s":136786},{"commit":"efc9857b8379","cpu_pct":119.35,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.3,"restarts":0,"service":"trader","state":"running","uptime_s":341244}],"cron":{"lab_ops":{"at":"2026-10-30T12:14:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-30T12:15:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-30T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T12:14:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T12:14:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
