# V0.3 comparison and evidence gates

V0.2 CI evidence: 14 tests passed; 18/72 synthetic geometry passes; 91 actual DEM values retrieved for an Alpine software benchmark; 0/4 sampled geometry passes; 0 verified links. See runs 46190038441 and 46190038690. No actual coastal route has been surveyed.

V0.3 computes ideal speed-of-light round trip delay for a generic 180 km terrestrial path and generic single-satellite bent-pipe models at 550, 8000 and 35786 km orbital altitude. Elevations are hypothetical, not orbital visibility predictions. The 90-degree equal-elevation case is a theoretical lower bound, not a valid configuration for distinct remote ground sites. Actual internet RTT includes routing and processing. Throughput, costs, coverage, weather reliability and service availability are not inferred.

## Regulatory and gateway evidence

Checked 2026-11-28: the Lebanese TRA FAQ says residential/individual Starlink subscriptions are not permitted under the current framework: https://www.tra.gov.lb/FAQs-Starlink . This is a dated evidence snapshot, not legal advice. Other satellite options remain unverified for individual use. The TRA spectrum licensing framework is at https://www.tra.gov.lb/Regulation-Spectrum-Management-and-licensing . A 2016 vendor announcement described a licensed 235 km Mediterranean microwave link to Lebanon; it is not proof of a feasible household link or a reachable gateway: https://www.globenewswire.com/fr/news-release/2016/02/08/965626/0/en/exalt-sets-new-world-record-for-microwave-link-distance.html .

The report explicitly marks missing eligibility, authorization, independence, hardware, budget and field-test evidence. No real route is deemed ready. No transmitting, scanning, or connecting to remote facilities is performed.

## Next

V0.4: simulated application-layer delivery under outages, latency and loss, benchmarked against simple retransmission. It will not create a physical internet connection. The experiment can remain offline and cost-free.

Run: python -m freelink.comparison
