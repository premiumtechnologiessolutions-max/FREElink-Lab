# FREElink V1.0 — feasibility decision
Date: 2026-11-28. Scope: an independent individual, zero equipment budget, no company, no verified authorized remote gateway. Goal: bidirectional Internet access that survives loss of Ogero infrastructure. No private site coordinates are recorded.

## Decision: HOLD physical deployment; proceed with evidence gathering only
Zero-cost software research succeeded. Zero-cost independent physical Internet has not been demonstrated. A physical link, an authorized endpoint with upstream connectivity independent of the failure being considered, compatible equipment and power are prerequisites. Software, cloud CI, VPNs, mesh, and retransmission cannot replace that link. We have not found a verified, lawful, zero-cost service for the stated situation. This is not a proof that every future option is impossible.

## Evidence from the repository
- V0.1: 7 tests, 72 synthetic scenarios, 18 ideal geometry passes, zero verified links. [CI](https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46188496852).
- V0.2: 14 tests; 91 DEM points fetched in an Alpine benchmark, 0/4 geometry passes. Not a Lebanon-Cyprus route survey. [DEM](https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46190038690).
- V0.3: 22 tests; hypothetical propagation RTT only, 5 technology options, no verified routes. [Comparison](https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46190170571).
- V0.4: 31 tests, 180 paired trials, 360 policy evaluations; backoff trades fewer failures for higher delay. [Transport](https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46190366407).
- V0.5: 37 tests, 3600 policy evaluations; selected cap 1 (existing baseline); no new candidate qualified. [Scientist](https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46190674097).
- V0.6: 40 tests, dashboard published. [Deployment](https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46191505580).

Counts refer to separate software runs, not real links. No novelty, measured bandwidth, equipment price or regulatory approval is established.

## Route shortlist
| Option | Physical independence possible? | Individual availability / authorization | Zero-cost feasibility |
| --- | --- | --- | --- |
| Authorized satellite service (LEO/GEO) | Yes, subject to gateway and backhaul | No verified eligible service; Starlink individual residential currently not permitted per TRA | Not established |
| Authorized international terrestrial wireless | Yes, with consenting independent gateway | No gateway, site survey or authorization established | Not established |
| Local ISP, cellular, bonding, VPN | Not established under common upstream outage | Separate access does not prove independent upstream | Does not meet requirement without verified independent path |
| Offline caching / DTN | No live Internet without a path | Useful as an adjunct | Software prototype possible |

Regulatory snapshot: TRA [Starlink FAQ](https://www.tra.gov.lb/FAQs-Starlink) (published 2026-03-17) states that individual/residential subscriptions are not permitted under the current framework and a minimum USD 100 monthly subscription applies under license conditions. TRA [spectrum licensing regulation](https://www.tra.gov.lb/Regulation-Spectrum-Management-and-licensing), [service licensing regulation](https://www.tra.gov.lb/Regulation-Service-Providers-Licensing) and [application forms](https://www.tra.gov.lb/Spectrum-licensing-Application-Forms) provide routes for inquiry. Eligibility of an independent researcher for experimental authorization, permission for international data carriage and fees are unresolved. No inference of permission from an experimental license category. Check with TRA before transmitting.

## Next evidence gates (no equipment purchase)
1. Ask TRA in writing whether an individual can apply for a research-only radio authorization; whether an international bidirectional IP experiment is eligible; which approvals, documentation and fees apply.
2. Ask authorized operators or academic research partners whether a legally usable independent upstream gateway and loaned equipment are available. No assumption that a partner will agree.
3. Define target bandwidth, latency, availability and outage scope; obtain documented end-to-end route dependencies and costs before a detailed site survey.
4. Only with permission, equipment, suitable power and a consenting gateway, perform a supervised field test isolating Ogero-dependent access; measure throughput, delay and sustained bidirectional IP reachability. Do not disrupt public networks.
5. If no feasible route is identified, stop physical development rather than spend money on unsupported claims. Retain the software lab as a research asset.

No request has been sent to authorities or partners. This report is an engineering screening, not legal advice or a completed physical prototype.
