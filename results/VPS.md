# VPS · 2026-10-30 02:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 168 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 4h · restarts 50 · CPU 0.2% · mem 59 MiB of 256 MiB (23%)
- **db** running (healthy) · up 11d 10h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 1h 23m · restarts 12 · CPU 4.2% · mem 457 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 4h · restarts 15 · CPU 0.3% · mem 55 MiB of 192 MiB (29%)
- **lab-sync** running · up 1d 4h · restarts 15 · CPU 0.1% · mem 180 MiB of 320 MiB (56%)
- **research** running · up 1d 4h · restarts 15 · CPU 0.0% · mem 711 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 3d 13h · restarts 0 · CPU 10.9% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.46 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.0 of 95.8 GB used

## Checkout
- main @ 6f026e7 (code 8e000b2) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-30 02:43 UTC (0m ago) · HEAD last moved 10-30 02:28 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 02:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 02:40 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-30 02:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 02:43 UTC (0m ago)) · broker connected · 18 position(s), 0 order(s)
- bundle: Trader 6168391acc4e · Lab 6168391acc4e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 02:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T02:44:01+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"8e000b2","commit":"6f026e7","head_moved":"2026-10-30T02:28:45+00:00","last_fetch":"2026-10-30T02:43:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":168.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":102351},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":987518},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":102527},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":987518},{"commit":null,"cpu_pct":4.22,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":457.1,"restarts":12,"service":"harvester","state":"running","uptime_s":5003},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":55.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":102566},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":180.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":102580},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":711.0,"restarts":15,"service":"research","state":"running","uptime_s":102526},{"commit":"efc9857b8379","cpu_pct":10.95,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":306984}],"cron":{"lab_ops":{"at":"2026-10-30T02:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T02:40:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-30T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.46,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T02:43:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6168391acc4e","bundle_pending":null,"lab_bundle":"6168391acc4e","last_ok":"2026-10-30T02:43:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":18,"role":"primary"}}
```
