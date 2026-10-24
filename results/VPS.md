# VPS · 2026-10-24 14:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 9 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 31 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 22h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 18m · restarts 48 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 9m · restarts 9 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 9 · CPU 0.0% · mem 88 MiB of 256 MiB (34%)
- **research** running · up 9m · restarts 9 · CPU 0.0% · mem 178 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 2d 4h · restarts 0 · CPU 1.5% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 015a09f (code c94e2b4) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-24 14:27 UTC (0m ago) · HEAD last moved 10-24 14:18 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 14:27 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 14:25 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-24 14:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 14:27 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 14:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T14:28:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"c94e2b4","commit":"015a09f","head_moved":"2026-10-24T14:18:08+00:00","last_fetch":"2026-10-24T14:27:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":434},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":511360},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":31,"service":"dashboard","state":"running","uptime_s":571},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.4,"restarts":0,"service":"db","state":"running","uptime_s":511360},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":48,"service":"harvester","state":"running","uptime_s":1137},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":564},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":88.3,"restarts":9,"service":"lab-sync","state":"running","uptime_s":604},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":177.6,"restarts":9,"service":"research","state":"running","uptime_s":566},{"commit":"efc9857b8379","cpu_pct":1.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.4,"restarts":0,"service":"trader","state":"running","uptime_s":187575}],"cron":{"lab_ops":{"at":"2026-10-24T14:27:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T14:25:01+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-24T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T14:27:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T14:27:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
