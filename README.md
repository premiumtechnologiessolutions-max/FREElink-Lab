# FREElink Lab

Experimental connectivity research. **Simulation only** — no radio transmissions, network access attempts, or real Internet gateway.

Goal: evaluate physical paths independent of a terrestrial provider using reproducible, falsifiable engineering models. No claim of a working independent connection, novel invention, or regulatory approval.

## Run
Python 3.11+; no third-party dependencies.
```sh
python -m unittest discover -s tests -v
python -m freelink --output results/baseline.json
```
On GitHub: Actions → Research CI → Run workflow (once the workflow is present on main). The JSON and CSV reports are downloadable artifacts. Runs are finite and tied to repository research; no persistent cloud hosting.

## Model
The baseline uses a synthetic 150 m coastal endpoint and 180 km sea path, not an actual home or remote station. It sweeps endpoint heights and effective Earth radius factors. Smooth-sea geometry is optimistic: no terrain, clutter, measured weather, antenna hardware, link budget, permission, or verified gateway. A clearance pass does not prove connectivity.

See [research methodology](docs/methodology.md) and [roadmap](docs/roadmap.md). Keep personal coordinates, credentials, and unpublished intellectual property out of this repository.
