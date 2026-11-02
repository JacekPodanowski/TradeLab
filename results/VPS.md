# VPS · 2026-11-02 01:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 8m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 9m · restarts 53 · CPU 1.2% · mem 73 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 56m · restarts 20 · CPU 23.0% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 9h 9m · restarts 2 · CPU 0.8% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 9h 9m · restarts 2 · CPU 0.0% · mem 135 MiB of 256 MiB (53%)
- **research** running · up 9h 8m · restarts 2 · CPU 30.1% · mem 561 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 9h 29m · restarts 0 · CPU 2.8% · mem 185 MiB of 512 MiB (36%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.2 of 95.8 GB used

## Checkout
- main @ 8a62031 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 01:49 UTC (0m ago) · HEAD last moved 11-02 01:36 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 01:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 01:50 UTC (-1m ago), exit 0, 5.6 s
- trader_autodeploy: last 11-02 01:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 01:49 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 01:50 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T01:50:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"8a62031","head_moved":"2026-11-02T01:36:55+00:00","last_fetch":"2026-11-02T01:49:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":32939},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1243482},{"commit":null,"cpu_pct":1.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":32958},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1243482},{"commit":null,"cpu_pct":23.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":387.8,"restarts":20,"service":"harvester","state":"running","uptime_s":32199},{"commit":null,"cpu_pct":0.83,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":32991},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":134.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":32955},{"commit":null,"cpu_pct":30.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":561.1,"restarts":2,"service":"research","state":"running","uptime_s":32927},{"commit":"efc9857b8379","cpu_pct":2.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":185.4,"restarts":0,"service":"trader","state":"running","uptime_s":34148}],"cron":{"lab_ops":{"at":"2026-11-02T01:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T01:50:07+00:00","exit":0,"seconds":5.6},"trader_autodeploy":{"at":"2026-11-02T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T01:50:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T01:49:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
