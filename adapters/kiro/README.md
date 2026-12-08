# Kiro adapter

1. Add this repository at `.lcars/` (see `../README.md`).
2. Copy `lcars-design.md` to `.kiro/steering/lcars-design.md`.

The steering file uses `inclusion: auto`, so Kiro loads it when a request matches its description. Change `inclusion` to `always` to load it in every session.
