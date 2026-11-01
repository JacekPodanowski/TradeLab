# VPS · 2026-11-01 18:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 27m · restarts 53 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 1h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 1h 14m · restarts 20 · CPU 7.3% · mem 446 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 1h 27m · restarts 2 · CPU 0.2% · mem 68 MiB of 192 MiB (36%)
- **lab-sync** running · up 1h 27m · restarts 2 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 1h 26m · restarts 2 · CPU 1.1% · mem 412 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 1h 47m · restarts 0 · CPU 0.5% · mem 176 MiB of 512 MiB (34%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ c5139ae (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-01 18:07 UTC (0m ago) · HEAD last moved 11-01 18:00 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 18:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 18:05 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 11-01 18:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 18:07 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 18:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T18:08:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"c5139ae","head_moved":"2026-11-01T18:00:01+00:00","last_fetch":"2026-11-01T18:07:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":5218},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1215761},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":5237},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.9,"restarts":0,"service":"db","state":"running","uptime_s":1215761},{"commit":null,"cpu_pct":7.26,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":445.6,"restarts":20,"service":"harvester","state":"running","uptime_s":4478},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":5270},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":5234},{"commit":null,"cpu_pct":1.11,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":412.3,"restarts":2,"service":"research","state":"running","uptime_s":5206},{"commit":"efc9857b8379","cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":176.2,"restarts":0,"service":"trader","state":"running","uptime_s":6427}],"cron":{"lab_ops":{"at":"2026-11-01T18:07:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T18:05:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-11-01T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T18:07:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T18:07:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
