# VPS · 2026-10-27 14:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 8 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 11m · restarts 43 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 22h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 6m · restarts 6 · CPU 22.6% · mem 426 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 11m · restarts 8 · CPU 58.1% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 11m · restarts 8 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 10m · restarts 8 · CPU 218.8% · mem 1535 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 76.3% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ 337b397 (code 647d902) · behind main 0 (as of the last fetch) · 21 changed tracked file(s)
- last fetch 10-27 14:33 UTC (0m ago) · HEAD last moved 10-27 14:22 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 14:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 14:30 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-27 14:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 14:33 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 238 task(s), about 0.1 h · status 10-27 14:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T14:34:04+00:00","checkout":{"behind":0,"branch":"main","changed":21,"code_commit":"647d902","commit":"337b397","head_moved":"2026-10-27T14:22:43+00:00","last_fetch":"2026-10-27T14:33:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":466},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":770920},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.9,"restarts":43,"service":"dashboard","state":"running","uptime_s":703},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.6,"restarts":0,"service":"db","state":"running","uptime_s":770920},{"commit":null,"cpu_pct":22.63,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":426.5,"restarts":6,"service":"harvester","state":"running","uptime_s":399},{"commit":null,"cpu_pct":58.13,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.3,"restarts":8,"service":"lab-api","state":"running","uptime_s":698},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.5,"restarts":8,"service":"lab-sync","state":"running","uptime_s":703},{"commit":null,"cpu_pct":218.83,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1535.0,"restarts":8,"service":"research","state":"running","uptime_s":619},{"commit":"efc9857b8379","cpu_pct":76.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.9,"restarts":0,"service":"trader","state":"running","uptime_s":90386}],"cron":{"lab_ops":{"at":"2026-10-27T14:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T14:30:05+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-27T14:07:03+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":238,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T14:33:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T14:33:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
