# VPS · 2026-11-03 08:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 15h · restarts 2 · CPU 0.0% · mem 203 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 15h · restarts 53 · CPU 0.3% · mem 75 MiB of 256 MiB (29%)
- **db** running (healthy) · up 15d 15h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 13h 17m · restarts 22 · CPU 57.4% · mem 426 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1d 15h · restarts 2 · CPU 2.3% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 15h · restarts 2 · CPU 0.1% · mem 211 MiB of 512 MiB (41%)
- **research** running · up 1d 15h · restarts 2 · CPU 0.0% · mem 954 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 1d 15h · restarts 0 · CPU 5.5% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.2 of 95.8 GB used

## Checkout
- main @ 968cea0 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-03 08:00 UTC (0m ago) · HEAD last moved 11-03 07:56 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 08:00 UTC (1m ago), exit 0, 1.0 s
- lab_watchdog: last 11-03 08:00 UTC (0m ago), exit 0, 4.0 s
- trader_autodeploy: last 11-03 07:07 UTC (53m ago), exit 0, 7.9 s

## Trader
- primary: <hidden> · OFFLINE (lab-sync saw it 11-03 07:59 UTC (1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 07:58 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (1×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T08:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"968cea0","head_moved":"2026-11-03T07:56:01+00:00","last_fetch":"2026-11-03T08:00:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":203.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":141596},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1352139},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":141615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.6,"restarts":0,"service":"db","state":"running","uptime_s":1352139},{"commit":null,"cpu_pct":57.44,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":426.5,"restarts":22,"service":"harvester","state":"running","uptime_s":47850},{"commit":null,"cpu_pct":2.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":141648},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":210.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":141612},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":954.0,"restarts":2,"service":"research","state":"running","uptime_s":141584},{"commit":"efc9857b8379","cpu_pct":5.47,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":142805}],"cron":{"lab_ops":{"at":"2026-11-03T08:00:03+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-11-03T08:00:06+00:00","exit":0,"seconds":4.0},"trader_autodeploy":{"at":"2026-11-03T07:07:09+00:00","exit":0,"seconds":7.9}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T07:58:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T07:59:10+00:00","mode":"<hidden>","online":false,"orders":0,"positions":6,"role":"primary"}}
```
