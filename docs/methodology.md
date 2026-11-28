# Methodology

Hypothesis H1: a hypothetical long coastal path may clear the effective Earth curvature under some assumptions. Reject scenarios with insufficient clearance; do not equate passing geometry with a working radio link.

Effective radius R = k × 6371000 m. Approximate bulge at distance x on a path of length d: x(d-x)/(2R). First Fresnel radius: sqrt(lambda*x*(d-x)/d). Clearance heuristic: 60% of first Fresnel zone. k is a sensitivity parameter, not a prediction of actual atmospheric conditions.

Reference reading: ITU-R P.526 (diffraction), P.530 (terrestrial line-of-sight links), P.453 (radio refractivity), P.452 (interference). Official catalogue: https://www.itu.int/rec/R-REC-P/en . This simplified model does not implement those full recommendations.

Limitations: no digital elevation model, real site measurements, obstructions, atmospheric time-series, fading, spectrum coordination, antenna or power estimates, costs or availability. The synthetic frequency grid is for mathematical comparison only, not an authorization to transmit. A consenting authorized remote gateway and lawful spectrum access are mandatory before field trials. Zero budget is feasible for simulation, not demonstrated for physical Internet connectivity.
