# VPS · 2026-10-28 11:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 52m · restarts 14 · CPU 0.0% · mem 33 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 9d 18h · restarts 0 · CPU 4.1% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 53m · restarts 49 · CPU 0.2% · mem 49 MiB of 256 MiB (19%)
- **db** running (healthy) · up 9d 18h · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (22%)
- **harvester** running · up 33m · restarts 3 · CPU 6.7% · mem 444 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 53m · restarts 14 · CPU 2.2% · mem 44 MiB of 192 MiB (23%)
- **lab-sync** running · up 54m · restarts 14 · CPU 93.1% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 53m · restarts 14 · CPU 93.0% · mem 2209 MiB of 4096 MiB (54%)
- **trader** running (healthy) · up 1d 21h · restarts 0 · CPU 4.5% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ a5794fa (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 11:13 UTC (0m ago) · HEAD last moved 10-28 11:07 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 11:13 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 11:10 UTC (3m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-28 11:07 UTC (6m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 11:14 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 97 task(s), about 0.0 h · status 10-28 11:12 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T11:14:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"a5794fa","head_moved":"2026-10-28T11:07:46+00:00","last_fetch":"2026-10-28T11:13:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":33.0,"restarts":14,"service":"analyzer","state":"running","uptime_s":3172},{"commit":null,"cpu_pct":4.07,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":845320},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":49.4,"restarts":49,"service":"dashboard","state":"running","uptime_s":3221},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.6,"restarts":0,"service":"db","state":"running","uptime_s":845320},{"commit":null,"cpu_pct":6.68,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":443.5,"restarts":3,"service":"harvester","state":"running","uptime_s":2013},{"commit":null,"cpu_pct":2.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":44.2,"restarts":14,"service":"lab-api","state":"running","uptime_s":3205},{"commit":null,"cpu_pct":93.08,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.7,"restarts":14,"service":"lab-sync","state":"running","uptime_s":3253},{"commit":null,"cpu_pct":93.0,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2208.8,"restarts":14,"service":"research","state":"running","uptime_s":3220},{"commit":"efc9857b8379","cpu_pct":4.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.4,"restarts":0,"service":"trader","state":"running","uptime_s":164786}],"cron":{"lab_ops":{"at":"2026-10-28T11:13:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T11:10:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-28T11:07:08+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":97,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T11:12:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T11:14:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
