"""L4 Journal in the Lab: typed tables built from the Trader rows the Lab collected (docs/ARCHITECTURE.md §3).

    from tradelab.journal import Journal, read
    Journal(engine).sync()           # after every pull: new trader_journal rows -> decisions, orders, opens,
                                     # trades, events, equity; strategy versions -> the hash registry
    read.trades(engine, since=...)   # what the analyzer reads
"""
from .store import Journal

__all__ = ["Journal"]
