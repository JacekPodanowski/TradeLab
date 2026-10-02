# HEALTH 7d | uptime 73.0% | gaps 6 | reconnects 2 | orders 76 ok / 0 rejected
window 09-29 09:37 → 10-02 19:24 UTC (ends at the Trader's last collected row)

## GAPS (asleep, offline or stopped: bars not evaluated)
|start UTC|dur|why|positions affected|handled|
|09-30 23:05|10h02m|GAP+NOT_EVALUATED|7|7 closed offline (SL, TRAIL)|
|09-30 14:28|0h01m|GAP|5|5 resumed|
|09-30 12:52|0h05m|NOT_EVALUATED|2|2 resumed|
|09-30 10:10|0h05m|RESTART|2|2 resumed|
|09-29 22:20|11h49m|GAP+NOT_EVALUATED|1|1 resumed|
|09-29 09:46|0h03m|RESTART|0|none|

## ERRORS (grouped)
|code|count|first|last|example|
|LOOP_ERROR|26|09-29 20:45|10-02 11:24|No module named 'sqlalchemy'|
|TRACK_ERROR|7|09-30 10:25|09-30 10:25|BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|BROKER_LOST|5|09-30 10:09|09-30 14:37|BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|BROKER_NOT_CONFIGURED|3|09-29 09:37|09-29 13:40|icmarkets: fill in .env: CTRADER_ACCESS_TOKEN, CTRADER_REFRESH_TOKEN (see docs/B|
|BROKER_ERROR|2|09-30 12:52|09-30 14:29|CONNECT_FAILED: cannot connect to wss://demo.ctraderapi.com:5036:|
|RECONCILE_ERROR|2|09-30 10:09|09-30 10:15|INCORRECT_BOUNDARIES: Incorrect period boundaries|

## JOURNAL
trades 61 | open 14 | dropped 0 | hash changes 0 | versions loaded 12

## BAR DATA (the Lab's M1 cache; topped up hourly; stale = over 2 h behind on a trading day)
last top-up 2026-10-02 21:17 UTC (through the Trader) | failed: XAUUSD, XTIUSD
BTCUSD 59m | EURUSD 59m | GBPUSD 59m | NAS100 59m | USDJPY 59m | XAUUSD 2.0h | XTIUSD 2.0h
stale: none
