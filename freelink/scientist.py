"""Bounded offline hypothesis selection, not an LLM or a field experiment."""
import argparse
import itertools
import json
import statistics
from pathlib import Path
from .transport import channel_trace, simulate

CAPS=(1,2,3,4,6,8,12,16,24,32)
TRAIN_SEEDS=tuple(range(100,130))
HOLDOUT_SEEDS=tuple(range(1000,1030))
STRESS_SEEDS=tuple(range(2000,2020))
BASE_CONDITIONS=tuple(itertools.product((0.0,0.1,0.3),(0,30,120)))
STRESS_CONDITIONS=tuple(itertools.product((0.15,0.4,0.6),(15,90,180)))

def evaluate(cap, seeds, conditions):
    if cap not in CAPS:
        raise ValueError("unknown hypothesis")
    rows=[]
    for seed,(loss,outage) in itertools.product(seeds,conditions):
        trace=channel_trace(seed,600,loss,200,200+outage)
        r=simulate(trace,range(0,480,3),"fixed" if cap==1 else "adaptive",max_backoff=cap)
        n=r["offered"]
        # All offered packets count; unfinished work incurs a finite penalty.
        delay_sum=(r["mean_delivery_delay_slots"] or 0)*r["delivered"]
        cost=(r["failed_attempts"]+0.1*delay_sum+600*r["undelivered"])/n
        rows.append({"seed":seed,"loss":loss,"outage":outage,
                     "cost":cost,"delivery":r["delivery_fraction"],
                     "failed_attempts":r["failed_attempts"],
                     "conditional_delay":r["mean_delivery_delay_slots"]})
    return {"cap":cap,"trials":len(rows),"mean_cost":statistics.mean(r["cost"] for r in rows),
            "mean_delivery":statistics.mean(r["delivery"] for r in rows),
            "worst_delivery":min(r["delivery"] for r in rows),
            "mean_failed_attempts":statistics.mean(r["failed_attempts"] for r in rows),
            "rows":rows}

def select(training):
    return min(training,key=lambda r:(r["mean_cost"],r["cap"]))["cap"]

def paired_summary(candidate, baseline):
    keys=lambda r:(r["seed"],r["loss"],r["outage"])
    if [keys(r) for r in candidate["rows"]]!=[keys(r) for r in baseline["rows"]]:
        raise ValueError("unpaired experiments")
    diffs=[a["cost"]-b["cost"] for a,b in zip(candidate["rows"],baseline["rows"])]
    by_seed={}
    for row,diff in zip(candidate["rows"],diffs):
        by_seed.setdefault(row["seed"],[]).append(diff)
    means=[statistics.mean(v) for v in by_seed.values()]
    return {"mean_cost_delta":statistics.mean(diffs),
            "seeds":len(means),"seed_mean_delta_sd":statistics.stdev(means) if len(means)>1 else None,
            "delivery_delta":candidate["mean_delivery"]-baseline["mean_delivery"],
            "cost_improvement_fraction":-statistics.mean(diffs)/baseline["mean_cost"] if baseline["mean_cost"] else None}

def run():
    assert not (set(TRAIN_SEEDS)&set(HOLDOUT_SEEDS) or set(TRAIN_SEEDS)&set(STRESS_SEEDS) or set(HOLDOUT_SEEDS)&set(STRESS_SEEDS))
    training=[evaluate(c,TRAIN_SEEDS,BASE_CONDITIONS) for c in CAPS]
    winner=select(training)
    reports={}
    for name,seeds,conditions in (("holdout",HOLDOUT_SEEDS,BASE_CONDITIONS),("stress",STRESS_SEEDS,STRESS_CONDITIONS)):
        results={str(c):evaluate(c,seeds,conditions) for c in sorted({1,16,winner})}
        comparisons={str(c):paired_summary(results[str(winner)],results[str(c)]) for c in (1,16)}
        reports[name]={"evaluations":results,"candidate_vs_baselines":comparisons}
    h=reports["holdout"]["candidate_vs_baselines"]
    s=reports["stress"]["candidate_vs_baselines"]
    # Predefined conservative demonstration gate: better than both baselines,
    # no more than 0.5 percentage points average delivery degradation.
    qualified=all(r["mean_cost_delta"]<0 and r["delivery_delta"]>=-0.005 for r in (*h.values(),*s.values()))
    total=sum(r["trials"] for r in training)+sum(r["trials"] for split in reports.values() for r in split["evaluations"].values())
    return {"model":"bounded deterministic search over known retry policies",
            "selected_cap":winner,"training":training,"evaluation":reports,"policy_evaluations":total,
            "qualified_simulation_candidate":qualified,"verified_links":0,
            "objective":"per offered packet: failed attempts + 0.1 * delivered delay slots + 600 * undelivered packets, divided by offered count",
            "limitations":"Weights chosen for this experiment, not measured utility. Published holdout seeds must not be reused to claim independent validation after tuning. No LLM, field measurements, energy or bandwidth estimates, or novelty claim."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("results/scientist.json"))
    args=p.parse_args()
    r=run()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    print(f"Selected cap: {r['selected_cap']}; policy evaluations: {r['policy_evaluations']}; qualified simulation candidate: {r['qualified_simulation_candidate']}; verified links: 0")
    for name,split in r["evaluation"].items():
        for c,summary in split["candidate_vs_baselines"].items():
            print(f"{name} vs cap {c}: cost delta={summary['mean_cost_delta']:.6f}; delivery delta={summary['delivery_delta']:.6f}")
if __name__=="__main__":
    main()
