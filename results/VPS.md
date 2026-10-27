# VPS · 2026-10-27 14:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 8 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 22m · restarts 43 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 22h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 17m · restarts 6 · CPU 4.6% · mem 447 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 22m · restarts 8 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 22m · restarts 8 · CPU 0.0% · mem 95 MiB of 256 MiB (37%)
- **research** running · up 21m · restarts 8 · CPU 278.5% · mem 1716 MiB of 4096 MiB (42%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 107.1% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ f7af66a (code 647d902) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 14:44 UTC (0m ago) · HEAD last moved 10-27 14:37 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 14:44 UTC (1m ago), exit 0, 0.8 s
- lab_watchdog: last 10-27 14:45 UTC (0m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-27 14:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 14:44 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 200 task(s), about 0.1 h · status 10-27 14:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T14:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"647d902","commit":"f7af66a","head_moved":"2026-10-27T14:37:43+00:00","last_fetch":"2026-10-27T14:44:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":1125},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":771579},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.9,"restarts":43,"service":"dashboard","state":"running","uptime_s":1362},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.6,"restarts":0,"service":"db","state":"running","uptime_s":771579},{"commit":null,"cpu_pct":4.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":446.6,"restarts":6,"service":"harvester","state":"running","uptime_s":1058},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.3,"restarts":8,"service":"lab-api","state":"running","uptime_s":1357},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.8,"restarts":8,"service":"lab-sync","state":"running","uptime_s":1362},{"commit":null,"cpu_pct":278.49,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1716.2,"restarts":8,"service":"research","state":"running","uptime_s":1278},{"commit":"efc9857b8379","cpu_pct":107.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.9,"restarts":0,"service":"trader","state":"running","uptime_s":91045}],"cron":{"lab_ops":{"at":"2026-10-27T14:44:02+00:00","exit":0,"seconds":0.8},"lab_watchdog":{"at":"2026-10-27T14:45:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-27T14:07:03+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":200,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T14:44:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T14:44:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
