# VPS · 2026-10-30 11:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 18h · restarts 0 · CPU 106.2% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 13h · restarts 50 · CPU 10.0% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 18h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 57m · restarts 16 · CPU 60.4% · mem 440 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1d 13h · restarts 15 · CPU 14.4% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 195 MiB of 320 MiB (61%)
- **research** running · up 1d 13h · restarts 15 · CPU 3.3% · mem 819 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 21h · restarts 0 · CPU 109.1% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 4e0948e (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 11:19 UTC (0m ago) · HEAD last moved 10-30 11:06 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 11:19 UTC (0m ago), exit 0, 0.6 s
- lab_watchdog: last 10-30 11:20 UTC (-1m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-30 11:07 UTC (12m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 11:19 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 11:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T11:20:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"4e0948e","head_moved":"2026-10-30T11:06:50+00:00","last_fetch":"2026-10-30T11:19:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.1,"restarts":15,"service":"analyzer","state":"running","uptime_s":133310},{"commit":null,"cpu_pct":106.16,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1018478},{"commit":null,"cpu_pct":10.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":133487},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.4,"restarts":0,"service":"db","state":"running","uptime_s":1018478},{"commit":null,"cpu_pct":60.37,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":439.6,"restarts":16,"service":"harvester","state":"running","uptime_s":3443},{"commit":null,"cpu_pct":14.44,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.3,"restarts":15,"service":"lab-api","state":"running","uptime_s":133525},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":194.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":133540},{"commit":null,"cpu_pct":3.33,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":819.3,"restarts":15,"service":"research","state":"running","uptime_s":133486},{"commit":"efc9857b8379","cpu_pct":109.09,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.0,"restarts":0,"service":"trader","state":"running","uptime_s":337944}],"cron":{"lab_ops":{"at":"2026-10-30T11:19:02+00:00","exit":0,"seconds":0.6},"lab_watchdog":{"at":"2026-10-30T11:20:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-30T11:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T11:19:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T11:19:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
