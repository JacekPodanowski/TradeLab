# VPS · 2026-10-30 20:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 22h · restarts 15 · CPU 3.8% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 4h · restarts 0 · CPU 5.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 22h · restarts 50 · CPU 0.6% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 4h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 31m · restarts 23 · CPU 2.2% · mem 447 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1d 22h · restarts 15 · CPU 0.3% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 22h · restarts 15 · CPU 0.0% · mem 210 MiB of 320 MiB (66%)
- **research** running · up 1d 22h · restarts 15 · CPU 0.0% · mem 792 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 4d 7h · restarts 0 · CPU 2.2% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 0097710 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 20:40 UTC (0m ago) · HEAD last moved 10-30 20:32 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 20:40 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-30 20:40 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-30 20:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 20:40 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 20:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T20:41:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"0097710","head_moved":"2026-10-30T20:32:18+00:00","last_fetch":"2026-10-30T20:40:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":3.76,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":166970},{"commit":null,"cpu_pct":4.99,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1052138},{"commit":null,"cpu_pct":0.63,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.7,"restarts":50,"service":"dashboard","state":"running","uptime_s":167147},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.9,"restarts":0,"service":"db","state":"running","uptime_s":1052138},{"commit":null,"cpu_pct":2.23,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":446.9,"restarts":23,"service":"harvester","state":"running","uptime_s":1893},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":167185},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":210.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":167200},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":791.9,"restarts":15,"service":"research","state":"running","uptime_s":167146},{"commit":"efc9857b8379","cpu_pct":2.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":371604}],"cron":{"lab_ops":{"at":"2026-10-30T20:40:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-30T20:40:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-30T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T20:40:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T20:40:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
