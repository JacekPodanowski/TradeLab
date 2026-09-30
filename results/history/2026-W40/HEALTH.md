# HEALTH 7d | uptime 62.3% | gaps 5 | reconnects 2 | orders 26 ok / 0 rejected
window 09-29 09:37 → 09-30 17:33 UTC (ends at the Trader's last collected row)

## GAPS (asleep, offline or stopped: bars not evaluated)
|start UTC|dur|why|positions affected|handled|
|09-30 14:28|0h01m|GAP|5|5 resumed|
|09-30 12:52|0h05m|NOT_EVALUATED|2|2 resumed|
|09-30 10:10|0h05m|RESTART|2|2 resumed|
|09-29 22:20|11h49m|GAP+NOT_EVALUATED|1|1 resumed|
|09-29 09:46|0h03m|RESTART|0|none|

## ERRORS (grouped)
|code|count|first|last|example|
|LOOP_ERROR|16|09-29 20:45|09-30 10:10|Trading._say() got multiple values for argument 'key'|
|TRACK_ERROR|7|09-30 10:25|09-30 10:25|BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|BROKER_LOST|5|09-30 10:09|09-30 14:37|BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|BROKER_NOT_CONFIGURED|3|09-29 09:37|09-29 13:40|icmarkets: fill in .env: CTRADER_ACCESS_TOKEN, CTRADER_REFRESH_TOKEN (see docs/B|
|BROKER_ERROR|2|09-30 12:52|09-30 14:29|CONNECT_FAILED: cannot connect to wss://demo.ctraderapi.com:5036:|
|RECONCILE_ERROR|2|09-30 10:09|09-30 10:15|INCORRECT_BOUNDARIES: Incorrect period boundaries|

## JOURNAL
trades 13 | open 13 | dropped 0 | hash changes 0 | versions loaded 11

## BAR DATA (the Lab's M1 cache; topped up hourly; stale = over 2 h behind on a trading day)
last top-up 2026-09-30 17:28 UTC via trader
BTCUSD 11m | EURUSD 11m | GBPUSD 11m | NAS100 11m | USDJPY 11m | XAUUSD 11m | XTIUSD 11m
stale: none
