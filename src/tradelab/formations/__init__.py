"""The Formationer: tests the formations in formations/ on our history (docs/AI_TEAM.md). `step()` tests one
per call for the research worker; run.py has the rules."""


def step(root, data, cache=None, stop=None, **kw):
    from .run import step as _step
    return _step(root, data, cache, stop, **kw)
