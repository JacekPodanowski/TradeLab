# COSTS 2026-12-02T22:15Z (measured on the demo against config/costs.yaml)

Every fill the Trader made: price units, the median and its 90% interval (order statistics); slippage + = worse for us. The model's figure is backtest/fills.py's for the same order type and hour. A proposal needs ≥ 30 fills and an interval that excludes the model; **changing config/costs.yaml is the Executor's reviewed step** (it moves every backtest; say why in its comment). analyzer/costs.py; docs/REPORTS.md → COSTS.

## Proposals
- BTCUSD spread: spread 5 (measured 5 on 62, 0.25x the model) · **cheaper than the model: it lowers every backtest's costs**
- BTCUSD market entry: slippage 0.45 (measured 0.225 on 62, 0.04x the model) · **cheaper than the model: it lowers every backtest's costs**
- EURJPY spread: spread 0.012 (measured 0.012 on 30, 2.00x the model)
- GBPJPY spread: spread 0.009 (measured 0.009 on 30, 0.75x the model) · **cheaper than the model: it lowers every backtest's costs**
- GER40 spread: spread 0.3333 (measured 0.5 on 64, 0.28x the model) · **cheaper than the model: it lowers every backtest's costs**
- GER40 market entry: slippage 0 (measured 0 on 64, 0.00x the model)
- NAS100 spread: spread 0.9 (measured 0.9 on 60, 0.90x the model) · **cheaper than the model: it lowers every backtest's costs**
- NAS100 market entry: slippage 0 (measured 0 on 60, 0.00x the model)
- NAS100 stop exit: slippage 2.1 (measured 2.1 on 33, 4.20x the model)
- USDJPY spread: spread 0.002 (measured 0.002 on 37, 0.67x the model) · **cheaper than the model: it lowers every backtest's costs**
- XAUUSD spread: spread 0.085 (measured 0.09 on 34, 0.57x the model) · **cheaper than the model: it lowers every backtest's costs**
- XAUUSD market entry: slippage -0.06 (measured -0.03 on 34, -0.60x the model) · **cheaper than the model: it lowers every backtest's costs**
- XTIUSD spread: spread 0.02 (measured 0.02 on 34, 0.67x the model) · **cheaper than the model: it lowers every backtest's costs**
- XTIUSD market entry: slippage 0 (measured 0 on 34, 0.00x the model)

## Slippage by order type (a market entry against the bar close's quote: the Trader's slippage + its delay's drift, A-25)
|symbol|type|N|median|90% CI|model|x model|proposal|
|BTCUSD|market entry|62|0.225|[-3.68, 4.53]|5|0.04x|**slippage 0.45**|
|BTCUSD|stop exit|28|8.58|[5.77, 15.69]|10|0.86x|descriptive (n < 30)|
|EURJPY|market entry|30|0.0015|[-0, 0.004]|0.002|0.75x|the model holds|
|EURJPY|stop exit|3|0.004|-|0.004|1.00x|descriptive (n < 30)|
|EURUSD|market entry|13|1e-05|[-1e-05, 7e-05]|1e-05|1.00x|descriptive (n < 30)|
|EURUSD|stop exit|2|6.5e-05|-|2e-05|3.25x|descriptive (n < 30)|
|EURUSD|take-profit|2|-1.5e-05|-|0|-|descriptive (n < 30)|
|GBPJPY|market entry|30|0.0015|[-0, 0.004]|0.004|0.37x|the model holds|
|GBPJPY|stop exit|2|0.011|-|0.008|1.37x|descriptive (n < 30)|
|GBPUSD|market entry|9|-0|[-1e-05, 2e-05]|1.5e-05|-0.00x|descriptive (n < 30)|
|GBPUSD|stop exit|3|2e-05|-|3e-05|0.67x|descriptive (n < 30)|
|GER40|market entry|64|0|[-0.5, 0.5]|0.6|0.00x|**slippage 0**|
|GER40|stop exit|36|0.6|[0.3, 0.8]|0.6|1.00x|the model holds|
|GER40|take-profit|7|-1.3|[-1.8, -0.1]|0|-|descriptive (n < 30)|
|NAS100|market entry|60|0|[-0.5, 0.2]|0.5|0.00x|**slippage 0**|
|NAS100|stop exit|33|2.1|[0.9, 3.3]|0.5|4.20x|**slippage 2.1**|
|NAS100|take-profit|4|-0.5|-|0|-|descriptive (n < 30)|
|USDJPY|market entry|37|0.001|[0, 0.002]|0.0015|0.67x|the model holds|
|USDJPY|stop exit|4|0.0045|-|0.003|1.50x|descriptive (n < 30)|
|XAUUSD|market entry|34|-0.03|[-0.4, 0.03]|0.05|-0.60x|**slippage -0.06**|
|XAUUSD|stop exit|16|0.105|[0.05, 0.19]|0.1|1.05x|descriptive (n < 30)|
|XAUUSD|take-profit|2|-0.18|-|0|-|descriptive (n < 30)|
|XTIUSD|market entry|34|0|[-0.01, 0.01]|0.01|0.00x|**slippage 0**|
|XTIUSD|stop exit|12|0.001|[0, 0.007]|0.02|0.05x|descriptive (n < 30)|
|XTIUSD|take-profit|1|-0|-|0|-|descriptive (n < 30)|

## The Trader's delay (market entries: the drift from the bar close's quote to the one it ordered on; in the slippage above, never a proposal)
|symbol|N|median|90% CI|share of the slippage|
|BTCUSD|50|-0|[-5.52, -0]|-0%|
|EURJPY|30|-0|[-0, 0.002]|-0%|
|GBPJPY|30|-0|[-0, 0.002]|-0%|
|GER40|64|0|[0, 0]|-|
|NAS100|47|-0|[0, -0]|-|
|USDJPY|30|-0|[-0, 0.001]|-0%|
|XAUUSD|24|0|[-0.08, -0]|-|
|XTIUSD|21|0|[0, 0.005]|-|

## Spread (at the signal bar's close; x model = measured / the model at each fill's hour)
|symbol|N|median|90% CI|model|x model|x 90% CI|proposal|
|BTCUSD|62|5|[5, 5]|20|0.25x|[0.25, 0.25]|**spread 5**|
|EURJPY|30|0.012|[0.012, 0.012]|0.006|2.00x|[2.00, 2.00]|**spread 0.012**|
|EURUSD|13|1e-05|[1e-05, 1e-05]|2e-05|0.50x|[0.50, 0.50]|descriptive (n < 30)|
|GBPJPY|30|0.009|[0.009, 0.009]|0.012|0.75x|[0.75, 0.75]|**spread 0.009**|
|GBPUSD|9|2e-05|[1e-05, 2e-05]|4e-05|0.50x|[0.25, 0.50]|descriptive (n < 30)|
|GER40|64|0.5|[0.5, 0.5]|1.8|0.28x|[0.28, 0.28]|**spread 0.3333**|
|NAS100|60|0.9|[0.9, 0.9]|1|0.90x|[0.90, 0.90]|**spread 0.9**|
|USDJPY|37|0.002|[0.002, 0.002]|0.003|0.67x|[0.67, 0.67]|**spread 0.002**|
|XAUUSD|34|0.09|[0.07, 0.1]|0.15|0.57x|[0.47, 0.67]|**spread 0.085**|
|XTIUSD|34|0.02|[0.02, 0.02]|0.03|0.67x|[0.67, 0.67]|**spread 0.02**|

## Swaps (each trade held over a rollover: the swap charged per unit and night, price units, negative = paid, as config/costs.yaml; A-02)
- none recorded yet

## Spread by local hour (the hours of config/costs.yaml's spread_by_hour; N ≥ 5)
|symbol|hour|N|median|model|x model|
|BTCUSD|11|13|5|20|0.25x|
|BTCUSD|12|12|5|20|0.25x|
|BTCUSD|13|10|5|20|0.25x|
|EURJPY|20|21|0.012|0.006|2.00x|
|EURJPY|21|9|0.012|0.006|2.00x|
|EURUSD|09|5|1e-05|2e-05|0.50x|
|GBPJPY|20|21|0.009|0.012|0.75x|
|GBPJPY|21|9|0.009|0.012|0.75x|
|GER40|12|8|0.5|1.2|0.42x|
|GER40|16|5|0.5|1.2|0.42x|
|GER40|18|40|0.5|1.8|0.28x|
|NAS100|09|37|0.9|1|0.90x|
|NAS100|13|6|0.9|1|0.90x|
|USDJPY|20|21|0.002|0.003|0.67x|
|USDJPY|21|9|0.002|0.003|0.67x|
|XAUUSD|05|5|0.1|0.15|0.67x|
|XAUUSD|09|5|0.07|0.15|0.47x|
|XTIUSD|11|11|0.02|0.03|0.67x|
|XTIUSD|13|5|0.02|0.03|0.67x|
|XTIUSD|23|6|0.02|0.03|0.67x|
