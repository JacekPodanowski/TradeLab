# VPS · 2026-10-28 09:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 12 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 47 · CPU 1.5% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 16h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 35m · restarts 14 · CPU 10.5% · mem 446 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 10m · restarts 12 · CPU 9.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 12 · CPU 1.2% · mem 92 MiB of 256 MiB (36%)
- **research** running · up 10m · restarts 12 · CPU 148.2% · mem 698 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 19h · restarts 0 · CPU 112.8% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.9 of 95.8 GB used

## Checkout
- main @ 4b28bf0 (code 7a170ac) · behind main 0 (as of the last fetch) · 18 changed tracked file(s)
- last fetch 10-28 08:59 UTC (0m ago) · HEAD last moved 10-28 08:57 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 7a170ac · dashboard 7a170ac · lab-api 7a170ac · lab-sync 7a170ac · research 7a170ac · trader efc9857 · main's code 7a170ac

## Cron
- lab_ops: last 10-28 09:00 UTC (0m ago), exit 0, 0.0 s
- lab_watchdog: last 10-28 09:00 UTC (0m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-28 08:07 UTC (52m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 08:59 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader d69029a52b6e · Lab d69029a52b6e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 08:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T09:00:05+00:00","checkout":{"behind":0,"branch":"main","changed":18,"code_commit":"7a170ac","commit":"4b28bf0","head_moved":"2026-10-28T08:57:44+00:00","last_fetch":"2026-10-28T08:59:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7a170ac","dashboard":"7a170ac","lab-api":"7a170ac","lab-sync":"7a170ac","research":"7a170ac","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":12,"service":"analyzer","state":"running","uptime_s":549},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":837281},{"commit":null,"cpu_pct":1.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":47,"service":"dashboard","state":"running","uptime_s":598},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.5,"restarts":0,"service":"db","state":"running","uptime_s":837281},{"commit":null,"cpu_pct":10.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":445.9,"restarts":14,"service":"harvester","state":"running","uptime_s":2141},{"commit":null,"cpu_pct":9.63,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":12,"service":"lab-api","state":"running","uptime_s":649},{"commit":null,"cpu_pct":1.19,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":91.6,"restarts":12,"service":"lab-sync","state":"running","uptime_s":652},{"commit":null,"cpu_pct":148.2,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":697.6,"restarts":12,"service":"research","state":"running","uptime_s":637},{"commit":"efc9857b8379","cpu_pct":112.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.9,"restarts":0,"service":"trader","state":"running","uptime_s":156747}],"cron":{"lab_ops":{"at":"2026-10-28T09:00:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-28T09:00:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-28T08:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T08:59:16+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d69029a52b6e","bundle_pending":null,"lab_bundle":"d69029a52b6e","last_ok":"2026-10-28T08:59:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
