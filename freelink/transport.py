"""Offline packet delivery simulation; no sockets or actual transmissions."""
import argparse
import itertools
import json
import random
import statistics
from collections import deque
from pathlib import Path

def channel_trace(seed, slots, loss, down_start, down_end):
    if not isinstance(slots,int) or slots < 1 or not 0 <= loss <= 1 or not 0 <= down_start <= down_end <= slots:
        raise ValueError("invalid channel parameters")
    rng=random.Random(seed)
    return tuple(rng.random() >= loss and not down_start <= t < down_end for t in range(slots))

def simulate(trace, arrivals, policy, max_backoff=16):
    """One head-of-line packet per slot, instant perfect ACK, fixed-size packets."""
    if policy not in ("fixed","adaptive") or not isinstance(max_backoff,int) or max_backoff < 1:
        raise ValueError("invalid policy")
    arrivals=list(arrivals)
    if any(not isinstance(t,int) or not 0 <= t < len(trace) for t in arrivals) or arrivals!=sorted(arrivals):
        raise ValueError("arrivals must be sorted valid slot indices")
    queue=deque()
    attempts=failed=delivered=0
    delay=[]
    i=0
    ready=0
    streak=0
    for t,good in enumerate(trace):
        while i<len(arrivals) and arrivals[i]==t:
            queue.append(t)
            i+=1
        if not queue or t<ready:
            continue
        attempts+=1
        if good:
            delay.append(t-queue.popleft()+1)
            delivered+=1
            streak=0
            ready=t+1
        else:
            failed+=1
            streak+=1
            wait=1 if policy=="fixed" else min(max_backoff,2**min(streak,30))
            ready=t+wait
    n=len(arrivals)
    return {"policy":policy,"offered":n,"delivered":delivered,"undelivered":n-delivered,
            "delivery_fraction":delivered/n if n else None,"attempts":attempts,
            "failed_attempts":failed,"mean_delivery_delay_slots":statistics.mean(delay) if delay else None,
            "attempts_per_delivery":attempts/delivered if delivered else None}

def compare():
    slots=600
    arrivals=range(0,480,3)
    rows=[]
    for loss,outage,seed in itertools.product((0.0,0.1,0.3),(0,30,120),range(20)):
        trace=channel_trace(seed,slots,loss,200,200+outage)
        fixed=simulate(trace,arrivals,"fixed")
        adaptive=simulate(trace,arrivals,"adaptive")
        rows.append({"seed":seed,"loss_probability":loss,"outage_slots":outage,
                     "fixed":fixed,"adaptive":adaptive})
    groups=[]
    for loss,outage in itertools.product((0.0,0.1,0.3),(0,30,120)):
        selected=[r for r in rows if r["loss_probability"]==loss and r["outage_slots"]==outage]
        group={"loss_probability":loss,"outage_slots":outage}
        for p in ("fixed","adaptive"):
            group[p]={key:statistics.mean(r[p][key] for r in selected)
                      for key in ("delivery_fraction","failed_attempts","mean_delivery_delay_slots","attempts")}
        groups.append(group)
    return {"model":"slotted stop-and-wait with ideal ACK; synthetic shared channel",
            "paired_trials":len(rows),"policy_evaluations":2*len(rows),"slots":slots,
            "adaptive_max_backoff_slots":16,"groups":groups,"trials":rows,
            "verified_links":0,"limitations":"No physical link, real RTT, bandwidth estimate, congestion control or ACK loss. Delays exclude undelivered packets. Fixed policy retries every slot; adaptive backs off after consecutive failures. This is a comparison of known approaches, not claimed invention."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("results/transport.json"))
    args=p.parse_args()
    r=compare()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    print(f"Paired trials: {r['paired_trials']}; policy evaluations: {r['policy_evaluations']}; verified links: 0")
    for g in r["groups"]:
        f,a=g["fixed"],g["adaptive"]
        print(f"loss={g['loss_probability']:.1f} outage={g['outage_slots']:3d} fixed/adaptive delivery={f['delivery_fraction']:.3f}/{a['delivery_fraction']:.3f} failed={f['failed_attempts']:.1f}/{a['failed_attempts']:.1f} delay={f['mean_delivery_delay_slots']:.1f}/{a['mean_delivery_delay_slots']:.1f}")
if __name__=="__main__":
    main()
