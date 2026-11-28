# V0.4 offline transport benchmark

V0.3 verified 22 software tests and zero real links. V0.4 compares fixed-slot retransmission and capped exponential backoff, both standard approaches, on identical pre-generated per-slot success/failure traces. No new protocol or measured advantage is claimed. 20 deterministic seeds per combination of 3 loss probabilities and 3 outage lengths give 180 paired trials. Each simulation has 600 abstract slots and 160 packet arrivals. Both policies have the same queue discipline and horizon, one transmission attempt per slot, perfect instantaneous acknowledgements, and no packet-size variation.

Metrics: delivery fraction includes undelivered packets; mean delivery delay is conditional on delivery; failed attempts and total attempts are separate. Backoff can reduce wasted attempts but delay recovery or reduce delivery. Do not compare mean delay alone when delivery differs. No slots-to-seconds conversion, throughput in Mbps, energy or actual physical connectivity is inferred. A real protocol needs channel measurements, RTT/ACK modeling, interoperability, congestion control and a permitted physical path.

Run: python -m freelink.transport
Next: V0.5 bounded offline experiment selection with separate tuning and evaluation seeds. Avoid claiming autonomous AI or novel algorithms without evidence.
