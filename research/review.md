---
at: 2026-10-21 14:30 UTC
lab: not checked (Keeper's)
by: Developer
---
# The nightly test reds: the Lab's own environment, and a Sleep button that woke the PC
The nightly run is red because it runs inside a Lab container: LAB_MODE=vps and the real WebHarvester's state leaked into two tests. **Every test now sees a plain machine** (tests/conftest.py), and both reds pass under a simulated Lab environment, with the full suite green there. **The panel's Sleep this PC buttons sleep again**: on newer FastAPI they woke the PC instead. A top-up test bound to the real calendar was fixed too. The Keeper reads tomorrow's nightly (T-194).
