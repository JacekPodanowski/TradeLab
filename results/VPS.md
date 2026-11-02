# VPS · 2026-11-02 08:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 15h 47m · restarts 2 · CPU 0.0% · mem 182 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 16h · restarts 0 · CPU 3.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 15h 48m · restarts 53 · CPU 0.3% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 16h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 12m · restarts 21 · CPU 3.0% · mem 447 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 15h 48m · restarts 2 · CPU 0.6% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 15h 48m · restarts 2 · CPU 0.0% · mem 148 MiB of 512 MiB (29%)
- **research** running · up 15h 47m · restarts 2 · CPU 110.0% · mem 2572 MiB of 4096 MiB (63%)
- **trader** running (healthy) · up 16h 8m · restarts 0 · CPU 5.1% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.4 of 95.8 GB used

## Checkout
- main @ 06da64a (code 5dc714a) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 11-02 08:28 UTC (0m ago) · HEAD last moved 11-02 08:23 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 08:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 08:25 UTC (4m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-02 08:07 UTC (22m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 08:28 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 39 task(s), about 0.0 h · status 11-02 08:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T08:29:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"5dc714a","commit":"06da64a","head_moved":"2026-11-02T08:23:53+00:00","last_fetch":"2026-11-02T08:28:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":181.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":56876},{"commit":null,"cpu_pct":3.42,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1267419},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":56894},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1267419},{"commit":null,"cpu_pct":2.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":446.6,"restarts":21,"service":"harvester","state":"running","uptime_s":7974},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":56928},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":148.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":56892},{"commit":null,"cpu_pct":109.96,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2572.3,"restarts":2,"service":"research","state":"running","uptime_s":56864},{"commit":"efc9857b8379","cpu_pct":5.07,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.4,"restarts":0,"service":"trader","state":"running","uptime_s":58085}],"cron":{"lab_ops":{"at":"2026-11-02T08:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T08:25:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-02T08:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":39,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T08:28:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T08:28:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
