# VPS · 2026-10-28 10:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 14 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 18h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 20m · restarts 49 · CPU 1.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 18h · restarts 0 · CPU 6.9% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 0m · restarts 3 · CPU 3.5% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 20m · restarts 14 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 14 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 20m · restarts 14 · CPU 176.7% · mem 1715 MiB of 4096 MiB (42%)
- **trader** running (healthy) · up 1d 21h · restarts 0 · CPU 5.7% · mem 91 MiB of 512 MiB (18%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.1 of 95.8 GB used

## Checkout
- main @ 66cfa05 (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 10:40 UTC (0m ago) · HEAD last moved 10-28 10:35 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 10:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 10:40 UTC (0m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-28 10:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 10:40 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 217 task(s), about 0.1 h · status 10-28 10:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T10:41:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"66cfa05","head_moved":"2026-10-28T10:35:55+00:00","last_fetch":"2026-10-28T10:40:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":1192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":843339},{"commit":null,"cpu_pct":1.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.5,"restarts":49,"service":"dashboard","state":"running","uptime_s":1241},{"commit":null,"cpu_pct":6.9,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.0,"restarts":0,"service":"db","state":"running","uptime_s":843339},{"commit":null,"cpu_pct":3.51,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":421.5,"restarts":3,"service":"harvester","state":"running","uptime_s":33},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.6,"restarts":14,"service":"lab-api","state":"running","uptime_s":1224},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.0,"restarts":14,"service":"lab-sync","state":"running","uptime_s":1272},{"commit":null,"cpu_pct":176.67,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1715.2,"restarts":14,"service":"research","state":"running","uptime_s":1240},{"commit":"efc9857b8379","cpu_pct":5.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":90.9,"restarts":0,"service":"trader","state":"running","uptime_s":162805}],"cron":{"lab_ops":{"at":"2026-10-28T10:40:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T10:40:04+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-28T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.1},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":217,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T10:40:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T10:40:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
