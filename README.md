# FREElink Lab

Experimental connectivity research. **Simulation only** — no radio transmissions, network access attempts, or real Internet gateway.

Goal: evaluate physical paths independent of a terrestrial provider using reproducible, falsifiable engineering models. No claim of a working independent connection, novel invention, or regulatory approval.

## Run
Python 3.11+; no third-party dependencies.
```sh
python -m unittest discover -s tests -v
python -m freelink --output results/baseline.json
python -m freelink.comparison
python -m freelink.transport
python -m freelink.scientist
python -m freelink.dashboard
```
Open site/index.html for the standalone dashboard. GitHub Actions builds the dashboard artifact after each main push. Optional public Pages deployment: see [dashboard instructions](docs/dashboard-v06.md). Runs are finite, tied to repository research; no persistent cloud hosting.

## Model
The baseline uses a synthetic 150 m coastal endpoint and 180 km sea path, not an actual home or remote station. It sweeps endpoint heights and effective Earth radius factors. Smooth-sea geometry is optimistic: no terrain, clutter, measured weather, antenna hardware, link budget, permission, or verified gateway. A clearance pass does not prove connectivity.

See [methodology](docs/methodology.md), [terrain](docs/terrain-v02.md), [technology comparison](docs/comparison-v03.md), [transport](docs/transport-v04.md), [scientist](docs/scientist-v05.md), and [roadmap](docs/roadmap.md). Keep personal coordinates, credentials, and unpublished intellectual property out of this repository.

## V1.0 decision
[Feasibility report — HOLD physical deployment](docs/feasibility-v10.md). Software lab completed; physical access not demonstrated. [Research dashboard](https://premiumtechnologiessolutions-max.github.io/FREElink-Lab/).
