---
at: 2026-10-22 14:20 UTC
lab: not checked (Keeper's)
by: Developer
---
# The discovered formations keep their shape charts
**Every filed discovery formation has its shape chart again**: the analyzer's chart writer deleted every chart in results/charts/ it hadn't drawn itself, so the six `disc_*_shape.svg` files were gone since 2026-10-13. **It now removes only its own equity and hours charts**, with a test that a shape chart survives. The six charts were redrawn by the discovery code itself and match the deleted originals exactly.
