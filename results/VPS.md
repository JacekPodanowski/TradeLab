# VPS · 2026-10-25 12:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 7m · restarts 10 · CPU 0.0% · mem 84 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 19h · restarts 0 · CPU 4.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 11m · restarts 32 · CPU 0.3% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 6d 19h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 37m · restarts 79 · CPU 34.2% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 10h 11m · restarts 10 · CPU 1.1% · mem 22 MiB of 256 MiB (8%)
- **lab-sync** running · up 10h 12m · restarts 10 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 10h 10m · restarts 10 · CPU 121.8% · mem 1705 MiB of 6144 MiB (28%)
- **trader** running (healthy) · up 3d 2h · restarts 0 · CPU 6.4% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ 8798bf9 (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 12:22 UTC (0m ago) · HEAD last moved 10-25 12:12 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 12:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 12:20 UTC (2m ago), exit 0, 5.4 s
- trader_autodeploy: last 10-25 12:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 12:22 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 62 task(s), about 0.0 h · status 10-25 12:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T12:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"8798bf9","head_moved":"2026-10-25T12:12:51+00:00","last_fetch":"2026-10-25T12:22:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":83.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":36426},{"commit":null,"cpu_pct":4.73,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":590260},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.3,"restarts":32,"service":"dashboard","state":"running","uptime_s":36714},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.9,"restarts":0,"service":"db","state":"running","uptime_s":590260},{"commit":null,"cpu_pct":34.21,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":394.3,"restarts":79,"service":"harvester","state":"running","uptime_s":2222},{"commit":null,"cpu_pct":1.15,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":21.6,"restarts":10,"service":"lab-api","state":"running","uptime_s":36704},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.1,"restarts":10,"service":"lab-sync","state":"running","uptime_s":36721},{"commit":null,"cpu_pct":121.76,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":1705.0,"restarts":10,"service":"research","state":"running","uptime_s":36657},{"commit":"efc9857b8379","cpu_pct":6.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.3,"restarts":0,"service":"trader","state":"running","uptime_s":266475}],"cron":{"lab_ops":{"at":"2026-10-25T12:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T12:20:07+00:00","exit":0,"seconds":5.4},"trader_autodeploy":{"at":"2026-10-25T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":62,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T12:22:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T12:22:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
