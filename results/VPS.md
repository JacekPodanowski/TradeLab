# VPS · 2026-10-30 05:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 6h · restarts 15 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 12h · restarts 0 · CPU 4.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 7h · restarts 50 · CPU 0.2% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 11d 12h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 3h 57m · restarts 12 · CPU 2.7% · mem 465 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 7h · restarts 15 · CPU 42.4% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 7h · restarts 15 · CPU 0.0% · mem 176 MiB of 320 MiB (55%)
- **research** running · up 1d 7h · restarts 15 · CPU 104.9% · mem 1040 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 7.8% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.5 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.2 of 95.8 GB used

## Checkout
- main @ 36b17b8 (code 8e000b2) · behind main 0 (as of the last fetch) · 15 changed tracked file(s)
- last fetch 10-30 05:17 UTC (0m ago) · HEAD last moved 10-30 05:07 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 05:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 05:15 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-30 05:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 05:17 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 05:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T05:18:03+00:00","checkout":{"behind":0,"branch":"main","changed":15,"code_commit":"8e000b2","commit":"36b17b8","head_moved":"2026-10-30T05:07:05+00:00","last_fetch":"2026-10-30T05:17:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":111592},{"commit":null,"cpu_pct":4.45,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":996760},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":111769},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.9,"restarts":0,"service":"db","state":"running","uptime_s":996760},{"commit":null,"cpu_pct":2.73,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":465.1,"restarts":12,"service":"harvester","state":"running","uptime_s":14244},{"commit":null,"cpu_pct":42.44,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":111807},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":176.4,"restarts":15,"service":"lab-sync","state":"running","uptime_s":111822},{"commit":null,"cpu_pct":104.86,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1040.4,"restarts":15,"service":"research","state":"running","uptime_s":111768},{"commit":"efc9857b8379","cpu_pct":7.75,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":189.1,"restarts":0,"service":"trader","state":"running","uptime_s":316226}],"cron":{"lab_ops":{"at":"2026-10-30T05:17:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T05:15:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-30T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.5,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T05:17:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T05:17:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
