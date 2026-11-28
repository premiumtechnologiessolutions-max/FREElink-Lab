"""Ideal propagation bounds and explicit evidence gates; not service predictions."""
import argparse
import json
import math
from pathlib import Path
from .geometry import EARTH_RADIUS_M, LIGHT_SPEED_M_S, positive

def satellite_slant_km(altitude_km, elevation_deg):
    h=positive(altitude_km,"altitude_km")
    if not math.isfinite(elevation_deg) or not 0 <= elevation_deg <= 90:
        raise ValueError("elevation must be 0..90 degrees")
    r=EARTH_RADIUS_M/1000
    e=math.radians(elevation_deg)
    return math.sqrt((r+h)**2-(r*math.cos(e))**2)-r*math.sin(e)

def propagation_rtt_ms(one_way_km):
    return 2*positive(one_way_km,"one_way_km")*1e6/LIGHT_SPEED_M_S

def bent_pipe_rtt_ms(altitude_km, user_elevation_deg, gateway_elevation_deg):
    return propagation_rtt_ms(satellite_slant_km(altitude_km,user_elevation_deg)+
                              satellite_slant_km(altitude_km,gateway_elevation_deg))

GATES=("individual_eligibility","spectrum_permission","authorized_gateway",
       "independence_verified","hardware_available","budget_verified","field_test_passed")

def assess(gates):
    if set(gates)!=set(GATES) or any(v not in ("yes","no","unknown") for v in gates.values()):
        raise ValueError("provide all evidence gates with yes/no/unknown")
    missing=[k for k in GATES if gates[k]!="yes"]
    return {"evidence_gates":gates,"unmet_or_unknown":missing,
            "field_ready":not missing,"verified_links":int(not missing)}

def build_report():
    options=[]
    for label,h in (("generic LEO",550),("generic MEO",8000),("generic GEO",35786)):
        gates=dict.fromkeys(GATES,"unknown")
        cases=[{"elevation_deg_both_ends":e,"ideal_rtt_ms":bent_pipe_rtt_ms(h,e,e)}
               for e in (20,45,90)]
        options.append({"technology":label,"altitude_km":h,"cases":cases,
                        "assumptions":"single bent-pipe satellite; equal elevation assumed; not an actual paired site",
                        **assess(gates)})
    options.append({"technology":"generic over-water terrestrial path","distance_km":180,
                    "cases":[{"ideal_rtt_ms":propagation_rtt_ms(180)}],
                    "assumptions":"straight free-space path only; geometry and service not established",
                    **assess(dict.fromkeys(GATES,"unknown"))})
    starlink=dict.fromkeys(GATES,"unknown")
    starlink["individual_eligibility"]="no"
    options.append({"technology":"Starlink Lebanon individual residential",
                    "eligibility_source":"https://www.tra.gov.lb/FAQs-Starlink",
                    "source_checked_date":"2026-11-28","cases":[],**assess(starlink)})
    return {"model":"ideal propagation only, V0.3","options":options,
            "verified_links":0,"throughput_estimated":False,"cost_estimated":False,
            "limitations":"Excludes queues, processing, handovers, routing, atmospheric loss, real availability, link budgets and subscriptions. Numbers are not measured or guaranteed."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("results/comparison.json"))
    args=p.parse_args()
    report=build_report()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    for row in report["options"]:
        bounds=[c["ideal_rtt_ms"] for c in row["cases"]]
        interval=f"{min(bounds):.2f}..{max(bounds):.2f} ms" if bounds else "not modeled"
        print(f"{row['technology']}: ideal propagation RTT {interval}; field ready: {row['field_ready']}")
    print(f"Options: {len(report['options'])}; verified links: {report['verified_links']}")
    print("No throughput or real cost estimates.")

if __name__=="__main__":
    main()
