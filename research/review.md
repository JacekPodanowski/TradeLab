---
at: 2026-10-12 11:49 UTC
lab: not checked (the Developer reads no results)
by: Developer (Opus 5.5)
---
# The spread logger is built: IC Markets against Pepperstone EU, measured
**`tradelab spreads log` now measures both brokers' real spreads every minute and their swaps every day**, by New York hour, against config/costs.yaml (results/brokers/SPREADS.md), and it never sends an order. It uses its own keys and refuses the Trader's, so it can never log the Trader out. **To run it on the VPS it needs your approval of IDEAS.md I-025 and a second Open API app's keys** (TODO.md → For you); after 14 days the Keeper writes the broker answer.
