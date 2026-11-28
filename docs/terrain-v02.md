# V0.2 terrain model and decision gates

The terrain module subtracts sampled surface elevation, effective-Earth curvature and 60% first Fresnel radius from an ideal ray. It includes free-space attenuation using ITU-R P.525's physical formula. It does not implement full ITU-R P.530, atmospheric statistics, diffraction, interference, or equipment budgeting.

Data integration uses one request for 91 points from Open-Meteo's non-commercial elevation endpoint. The Copernicus GLO-90 source grid is 90 m; profile sample spacing is much wider, so unsampled terrain and clutter are not ruled out. Data-fetch errors fail the independent DEM job, never substitute synthetic data. This benchmark is in the Alps and is a software validation example, not a proposed relay or the user's home. No personal coordinates are collected. Attribution: Copernicus DEM via Open-Meteo, DOI https://doi.org/10.5270/ESA-c5d3d65 . Docs: https://open-meteo.com/en/docs/elevation-api .

Baseline V0.1 CI run 46188496852: 7 regression tests passed, 72 synthetic scenarios, 18 geometry passes, zero verified links. 18/72 is not a probability.

## Technology comparison (qualitative, not a feasibility verdict)

| Option | Physical independence | Unresolved conditions |
|---|---|---|
| Licensed terrestrial international link | Possible | consenting gateway, terrain, lawful spectrum, costs |
| Authorized LEO service | Possible | availability to individual, provider path, equipment, fees |
| Authorized GEO/VSAT service | Possible | gateway routing, equipment, licensing, latency and fees |
| Local terrestrial bonding | Not established | common infrastructure dependencies |

For a real route, first establish legal access and a consenting gateway; then obtain site survey data and measured or validated propagation inputs. Field trials remain blocked without permission and hardware. No costs, reliability or live service availability have been verified. No claim of zero-cost physical connectivity.

Run offline regressions: python -m unittest discover -s tests -v
Run bounded public data benchmark: python -m freelink.dem_study
References: https://www.itu.int/rec/R-REC-P.525-5-202411-I/en and https://www.itu.int/rec/R-REC-P.530-19-202509-I/en .
