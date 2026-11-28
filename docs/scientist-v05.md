# V0.5 Scientist: reproducible hypothesis selection

V0.4: 31 tests passed, 180 paired trials and 360 policy evaluations, no physical link verified (run 46190366407). V0.5 evaluates ten retry caps on 30 training seeds and nine channel conditions, then freezes the chosen cap before evaluation on 30 separate seeds and nine conditions plus 20 stress seeds and nine shifted conditions. The fixed retry cap of 1 and previous cap of 16 are baselines. The same trace is used across policies. Ties prefer lower cap. Results retain individual trials and paired seed-level descriptive variability.

The predeclared cost weights (failed attempts 1, delivered delay per slot 0.1, undelivered packet 600) are engineering choices, not empirical utility. Qualification requires lower mean cost versus both baselines on both evaluation sets and no more than 0.5 percentage points loss of average delivery versus either. No statistical significance is asserted. A candidate can be rejected. Public seeds are held apart from this training pass only; use fresh sealed seeds for future claims. Results cannot establish field performance, actual energy savings or novel intellectual property. This is finite automated search, not a generative AI scientist, no paid APIs, no always-on compute, no hardware control.

Run: python -m freelink.scientist

Next: dashboard of versioned research results, followed by a decision report. The physical gateway and regulatory evidence remain gating requirements; transport tuning does not solve them.
