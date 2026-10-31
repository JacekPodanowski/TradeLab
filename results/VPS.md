# VPS · 2026-10-31 08:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 9h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 9h · restarts 50 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **db** running (healthy) · up 12d 15h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 54m · restarts 1 · CPU 1.4% · mem 417 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 2d 9h · restarts 15 · CPU 0.2% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 9h · restarts 15 · CPU 0.0% · mem 220 MiB of 384 MiB (57%)
- **research** running · up 2d 9h · restarts 15 · CPU 0.1% · mem 899 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 4d 18h · restarts 0 · CPU 0.9% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.5 of 95.8 GB used

## Checkout
- main @ 3bd58cb (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-31 08:02 UTC (0m ago) · HEAD last moved 10-31 08:01 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 08:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 08:00 UTC (2m ago), exit 0, 4.0 s
- trader_autodeploy: last 10-31 07:07 UTC (56m ago), exit 0, 3.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 08:02 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 08:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T08:03:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"3bd58cb","head_moved":"2026-10-31T08:01:43+00:00","last_fetch":"2026-10-31T08:02:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":207893},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1093060},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":208069},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.5,"restarts":0,"service":"db","state":"running","uptime_s":1093060},{"commit":null,"cpu_pct":1.41,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":417.2,"restarts":1,"service":"harvester","state":"running","uptime_s":3286},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.3,"restarts":15,"service":"lab-api","state":"running","uptime_s":208108},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":219.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":208122},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":898.7,"restarts":15,"service":"research","state":"running","uptime_s":208068},{"commit":"efc9857b8379","cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.8,"restarts":0,"service":"trader","state":"running","uptime_s":412526}],"cron":{"lab_ops":{"at":"2026-10-31T08:02:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T08:00:06+00:00","exit":0,"seconds":4.0},"trader_autodeploy":{"at":"2026-10-31T07:07:04+00:00","exit":0,"seconds":3.5}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T08:02:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-31T08:02:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
