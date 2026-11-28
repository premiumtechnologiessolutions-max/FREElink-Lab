# Dashboard V0.6

V0.5 CI run 46190674097: 37 tests, 3600 evaluations, selected cap 1, no new candidate qualified, zero verified links.

Generate the standalone HTML using python -m freelink.dashboard. It recomputes the offline reports from current code and explicitly labels the historical public DEM benchmark. No live radio, private information, analytics, external script, paid API or persistent runner.

The Research dashboard workflow builds a downloadable HTML artifact on each main push. For an optional public website, enable Settings > Pages > Build and deployment > Source: GitHub Actions. Then Actions > Research dashboard > Run workflow, check publish. For automatic deployment on future pushes, set the repository Actions variable PUBLISH_DASHBOARD to true after enabling Pages. Deployment is opt-in; artifact generation does not require Pages. GitHub Pages serves static research, not a continuously running scientist. A new run is needed to refresh it. The site is public; never publish confidential research or private locations.

Next: V1.0 feasibility report, with unresolved physical, regulatory and cost gates explicitly documented.
