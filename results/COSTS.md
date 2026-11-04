# COSTS 2026-11-04T22:15Z (measured on the demo against config/costs.yaml)

Every fill the Trader made: price units, the median and its 90% interval (order statistics); slippage + = worse for us. The model's figure is backtest/fills.py's for the same order type and hour. A proposal needs ≥ 30 fills and an interval that excludes the model; **changing config/costs.yaml is the Executor's reviewed step** (it moves every backtest; say why in its comment). analyzer/costs.py; docs/REPORTS.md → COSTS.

## Proposals
- BTCUSD spread: spread 5 (measured 5 on 52, 0.25x the model) · **cheaper than the model: it lowers every backtest's costs**
- GER40 spread: spread 0.3333 (measured 0.5 on 39, 0.28x the model) · **cheaper than the model: it lowers every backtest's costs**
- NAS100 spread: spread 0.9 (measured 0.9 on 39, 0.90x the model) · **cheaper than the model: it lowers every backtest's costs**
- NAS100 market entry: slippage -0.1 (measured -0.1 on 39, -0.20x the model) · **cheaper than the model: it lowers every backtest's costs**

## Slippage by order type (a market entry against the bar close's quote: the Trader's slippage + its delay's drift, A-25)
|symbol|type|N|median|90% CI|model|x model|proposal|
|BTCUSD|market entry|52|0.225|[-3.68, 6.01]|5|0.04x|the model holds|
|BTCUSD|stop exit|26|8.58|[5.2, 15.69]|10|0.86x|descriptive (n < 30)|
|EURJPY|market entry|9|0.003|[-0.002, 0.008]|0.002|1.50x|descriptive (n < 30)|
|EURJPY|stop exit|2|0.0025|-|0.004|0.62x|descriptive (n < 30)|
|EURUSD|market entry|13|1e-05|[-1e-05, 7e-05]|1e-05|1.00x|descriptive (n < 30)|
|EURUSD|stop exit|2|6.5e-05|-|2e-05|3.25x|descriptive (n < 30)|
|EURUSD|take-profit|2|-1.5e-05|-|0|-|descriptive (n < 30)|
|GBPJPY|market entry|9|0.004|[-0.001, 0.015]|0.004|1.00x|descriptive (n < 30)|
|GBPJPY|stop exit|1|0.001|-|0.008|0.13x|descriptive (n < 30)|
|GBPUSD|market entry|9|-0|[-1e-05, 2e-05]|1.5e-05|-0.00x|descriptive (n < 30)|
|GBPUSD|stop exit|3|2e-05|-|3e-05|0.67x|descriptive (n < 30)|
|GER40|market entry|39|0|[0, 1]|0.6|0.00x|the model holds|
|GER40|stop exit|25|0.5|[0.2, 0.7]|0.6|0.83x|descriptive (n < 30)|
|GER40|take-profit|3|-1.3|-|0|-|descriptive (n < 30)|
|NAS100|market entry|39|-0.1|[-0.8, 0.2]|0.5|-0.20x|**slippage -0.1**|
|NAS100|stop exit|22|1.6|[0.4, 3.4]|0.5|3.20x|descriptive (n < 30)|
|NAS100|take-profit|4|-0.5|-|0|-|descriptive (n < 30)|
|USDJPY|market entry|16|0.001|[-0, 0.004]|0.0015|0.67x|descriptive (n < 30)|
|USDJPY|stop exit|4|0.0045|-|0.003|1.50x|descriptive (n < 30)|
|XAUUSD|market entry|22|-0.015|[-0.6, 0.08]|0.05|-0.30x|descriptive (n < 30)|
|XAUUSD|stop exit|12|0.07|[0.02, 0.19]|0.1|0.70x|descriptive (n < 30)|
|XAUUSD|take-profit|2|-0.18|-|0|-|descriptive (n < 30)|
|XTIUSD|market entry|24|0|[-0.01, 0.01]|0.01|0.00x|descriptive (n < 30)|
|XTIUSD|stop exit|12|0.001|[0, 0.007]|0.02|0.05x|descriptive (n < 30)|
|XTIUSD|take-profit|1|-0|-|0|-|descriptive (n < 30)|

## The Trader's delay (market entries: the drift from the bar close's quote to the one it ordered on; in the slippage above, never a proposal)
|symbol|N|median|90% CI|share of the slippage|
|BTCUSD|40|0|[-1.89, 0.08]|0%|
|EURJPY|9|0.002|[-0, 0.007]|67%|
|GBPJPY|9|0.003|[-0, 0.012]|75%|
|GER40|39|0|[0, 1]|-|
|NAS100|26|-0|[0, -0]|-|
|USDJPY|9|0.001|[-0, 0.006]|100%|
|XAUUSD|12|-0|[-0.66, 0.57]|-|
|XTIUSD|11|0|[-0.01, 0.03]|-|

## Spread (at the signal bar's close; x model = measured / the model at each fill's hour)
|symbol|N|median|90% CI|model|x model|x 90% CI|proposal|
|BTCUSD|52|5|[5, 5]|20|0.25x|[0.25, 0.25]|**spread 5**|
|EURJPY|9|0.012|[0.012, 0.012]|0.006|2.00x|[2.00, 2.00]|descriptive (n < 30)|
|EURUSD|13|1e-05|[1e-05, 1e-05]|2e-05|0.50x|[0.50, 0.50]|descriptive (n < 30)|
|GBPJPY|9|0.009|[0.008, 0.009]|0.012|0.75x|[0.67, 0.75]|descriptive (n < 30)|
|GBPUSD|9|2e-05|[1e-05, 2e-05]|4e-05|0.50x|[0.25, 0.50]|descriptive (n < 30)|
|GER40|39|0.5|[0.5, 0.5]|1.8|0.28x|[0.28, 0.28]|**spread 0.3333**|
|NAS100|39|0.9|[0.9, 0.9]|1|0.90x|[0.90, 0.90]|**spread 0.9**|
|USDJPY|16|0.002|[0.001, 0.002]|0.003|0.67x|[0.33, 0.67]|descriptive (n < 30)|
|XAUUSD|22|0.09|[0.06, 0.1]|0.15|0.60x|[0.40, 0.67]|descriptive (n < 30)|
|XTIUSD|24|0.02|[0.02, 0.02]|0.03|0.67x|[0.67, 0.67]|descriptive (n < 30)|

## Swaps (each trade held over a rollover: the swap charged per unit and night, price units, negative = paid, as config/costs.yaml; A-02)
- none recorded yet

## Spread by local hour (the hours of config/costs.yaml's spread_by_hour; N ≥ 5)
|symbol|hour|N|median|model|x model|
|BTCUSD|11|10|5|20|0.25x|
|BTCUSD|12|11|5|20|0.25x|
|BTCUSD|13|8|5|20|0.25x|
|EURJPY|21|9|0.012|0.006|2.00x|
|EURUSD|09|5|1e-05|2e-05|0.50x|
|GBPJPY|21|9|0.009|0.012|0.75x|
|GER40|12|8|0.5|1.2|0.42x|
|GER40|18|26|0.5|1.8|0.28x|
|NAS100|09|22|0.9|1|0.90x|
|USDJPY|21|9|0.002|0.003|0.67x|
|XTIUSD|13|5|0.02|0.03|0.67x|
|XTIUSD|23|6|0.02|0.03|0.67x|
