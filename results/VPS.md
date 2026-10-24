# VPS · 2026-10-24 23:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 23m · restarts 9 · CPU 0.0% · mem 161 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 6d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9h 25m · restarts 31 · CPU 1.1% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 7h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 0m · restarts 62 · CPU 174.6% · mem 455 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 9h 25m · restarts 9 · CPU 1.3% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 9h 26m · restarts 9 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 9h 25m · restarts 9 · CPU 124.6% · mem 354 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 1.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 77fad08 (code c94e2b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 23:43 UTC (0m ago) · HEAD last moved 10-24 23:32 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 23:43 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 23:40 UTC (4m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-24 23:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 23:43 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 23:42 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T23:44:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"c94e2b4","commit":"77fad08","head_moved":"2026-10-24T23:32:38+00:00","last_fetch":"2026-10-24T23:43:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":161.1,"restarts":9,"service":"analyzer","state":"running","uptime_s":33796},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":544721},{"commit":null,"cpu_pct":1.13,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":31,"service":"dashboard","state":"running","uptime_s":33933},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":544721},{"commit":null,"cpu_pct":174.63,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":454.8,"restarts":62,"service":"harvester","state":"running","uptime_s":8},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":33925},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.6,"restarts":9,"service":"lab-sync","state":"running","uptime_s":33965},{"commit":null,"cpu_pct":124.58,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":354.2,"restarts":9,"service":"research","state":"running","uptime_s":33927},{"commit":"efc9857b8379","cpu_pct":1.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.4,"restarts":0,"service":"trader","state":"running","uptime_s":220937}],"cron":{"lab_ops":{"at":"2026-10-24T23:43:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T23:40:03+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-24T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T23:42:16+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T23:43:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
