# VPS · 2026-11-02 22:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 5h · restarts 2 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 5h · restarts 53 · CPU 3.3% · mem 156 MiB of 256 MiB (61%)
- **db** running (healthy) · up 15d 6h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 56m · restarts 22 · CPU 35.0% · mem 403 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 5h · restarts 2 · CPU 2.0% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 5h · restarts 2 · CPU 116.8% · mem 189 MiB of 512 MiB (37%)
- **research** running · up 1d 5h · restarts 2 · CPU 130.0% · mem 1085 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 6h · restarts 0 · CPU 5.2% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.6 of 95.8 GB used

## Checkout
- main @ 8e4b5a5 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 22:39 UTC (0m ago) · HEAD last moved 11-02 22:33 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 22:39 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 11-02 22:40 UTC (0m ago), exit 0, 4.8 s
- trader_autodeploy: last 11-02 22:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 22:40 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 22:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T22:40:06+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"8e4b5a5","head_moved":"2026-11-02T22:33:47+00:00","last_fetch":"2026-11-02T22:39:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":206.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":107940},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1318483},{"commit":null,"cpu_pct":3.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":156.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":107958},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":1318483},{"commit":null,"cpu_pct":34.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":402.9,"restarts":22,"service":"harvester","state":"running","uptime_s":14193},{"commit":null,"cpu_pct":2.02,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":107992},{"commit":null,"cpu_pct":116.78,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":188.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":107956},{"commit":null,"cpu_pct":129.99,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1085.4,"restarts":2,"service":"research","state":"running","uptime_s":107928},{"commit":"efc9857b8379","cpu_pct":5.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.3,"restarts":0,"service":"trader","state":"running","uptime_s":109149}],"cron":{"lab_ops":{"at":"2026-11-02T22:39:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-11-02T22:40:06+00:00","exit":0,"seconds":4.8},"trader_autodeploy":{"at":"2026-11-02T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.6},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T22:39:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T22:40:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
