# VPS · 2026-10-28 01:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 47m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 48m · restarts 44 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 1h 2m · restarts 3 · CPU 3.1% · mem 573 MiB of 1152 MiB (50%)
- **lab-api** running (healthy) · up 1h 48m · restarts 9 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 49m · restarts 9 · CPU 0.4% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 1h 48m · restarts 9 · CPU 0.0% · mem 590 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 5.3% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 124b344 (code 5b1d600) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-28 01:01 UTC (0m ago) · HEAD last moved 10-28 00:46 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 01:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 01:00 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-28 00:07 UTC (54m ago), exit 0, 6.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 01:01 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 32efee46e6ad · Lab 32efee46e6ad · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 01:02 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T01:02:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"5b1d600","commit":"124b344","head_moved":"2026-10-28T00:46:56+00:00","last_fetch":"2026-10-28T01:01:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":6464},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":808600},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":44,"service":"dashboard","state":"running","uptime_s":6524},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":808600},{"commit":null,"cpu_pct":3.08,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":572.6,"restarts":3,"service":"harvester","state":"running","uptime_s":3750},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":6521},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.7,"restarts":9,"service":"lab-sync","state":"running","uptime_s":6540},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":589.5,"restarts":9,"service":"research","state":"running","uptime_s":6532},{"commit":"efc9857b8379","cpu_pct":5.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.8,"restarts":0,"service":"trader","state":"running","uptime_s":128066}],"cron":{"lab_ops":{"at":"2026-10-28T01:01:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T01:00:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-28T00:07:08+00:00","exit":0,"seconds":6.7}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T01:02:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"32efee46e6ad","bundle_pending":null,"lab_bundle":"32efee46e6ad","last_ok":"2026-10-28T01:01:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
