# VPS · 2026-11-05 04:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 11h · restarts 2 · CPU 0.0% · mem 253 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 11h · restarts 53 · CPU 0.8% · mem 33 MiB of 256 MiB (13%)
- **db** running (healthy) · up 17d 12h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 8h 49m · restarts 24 · CPU 11.8% · mem 596 MiB of 1152 MiB (52%)
- **lab-api** running (healthy) · up 3d 11h · restarts 2 · CPU 0.6% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 11h · restarts 2 · CPU 0.0% · mem 300 MiB of 512 MiB (59%)
- **research** running · up 3d 11h · restarts 2 · CPU 0.0% · mem 1658 MiB of 4096 MiB (40%)
- **trader** running (healthy) · up 3d 12h · restarts 0 · CPU 4.0% · mem 213 MiB of 512 MiB (42%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.1 of 95.8 GB used

## Checkout
- main @ 1e54a86 (code 5dc714a) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 11-05 04:32 UTC (0m ago) · HEAD last moved 11-05 04:17 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 04:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 04:30 UTC (2m ago), exit 0, 2.9 s
- trader_autodeploy: last 11-05 04:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 04:32 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 74d66066813d · Lab 74d66066813d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 04:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T04:33:03+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"5dc714a","commit":"1e54a86","head_moved":"2026-11-05T04:17:27+00:00","last_fetch":"2026-11-05T04:32:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":301917},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1512460},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":33.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":301935},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.7,"restarts":0,"service":"db","state":"running","uptime_s":1512460},{"commit":null,"cpu_pct":11.84,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":595.7,"restarts":24,"service":"harvester","state":"running","uptime_s":31788},{"commit":null,"cpu_pct":0.64,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":301969},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":299.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":301933},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1657.9,"restarts":2,"service":"research","state":"running","uptime_s":301905},{"commit":"efc9857b8379","cpu_pct":3.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.7,"restarts":0,"service":"trader","state":"running","uptime_s":303126}],"cron":{"lab_ops":{"at":"2026-11-05T04:32:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T04:30:05+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-11-05T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T04:32:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"74d66066813d","bundle_pending":null,"lab_bundle":"74d66066813d","last_ok":"2026-11-05T04:32:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
