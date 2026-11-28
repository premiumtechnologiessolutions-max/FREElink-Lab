"""Generate a standalone, mobile-friendly simulation report without network access."""
import argparse
import html
import itertools
import os
from pathlib import Path
from .geometry import screen
from .comparison import build_report
from .transport import compare
from .scientist import run

def collect():
    geometry=[screen(180,150,h,f,k) for h,f,k in itertools.product(
        (50,200,500,1000,1500,2000),(2.4,5,10),(0.8,1,4/3,2))]
    return {"geometry_count":len(geometry),"geometry_passes":sum(r["geometry_pass"] for r in geometry),
            "comparison":build_report(),"transport":compare(),"scientist":run(),
            "verified_links":0}

def render(data, revision="local"):
    esc=lambda x:html.escape(str(x),quote=True)
    s=data["scientist"]
    rows=[]
    for option in data["comparison"]["options"]:
        values=[x["ideal_rtt_ms"] for x in option["cases"]]
        delay=f"{min(values):.2f}–{max(values):.2f} ms" if values else "Not modeled"
        rows.append(f"<tr><td>{esc(option['technology'])}</td><td>{esc(delay)}</td><td>Not established</td></tr>")
    transport=[]
    for g in data["transport"]["groups"]:
        f,a=g["fixed"],g["adaptive"]
        transport.append(f"<tr><td>{g['loss_probability']:.0%}</td><td>{g['outage_slots']}</td><td>{f['delivery_fraction']:.1%} / {a['delivery_fraction']:.1%}</td><td>{f['failed_attempts']:.1f} / {a['failed_attempts']:.1f}</td><td>{f['mean_delivery_delay_slots']:.1f} / {a['mean_delivery_delay_slots']:.1f}</td></tr>")
    candidates=[]
    for r in sorted(s["training"],key=lambda x:x["mean_cost"]):
        candidates.append(f"<tr><td>{r['cap']}</td><td>{r['mean_cost']:.4f}</td><td>{r['mean_delivery']:.2%}</td></tr>")
    verdict="Qualified in simulation only" if s["qualified_simulation_candidate"] else "No new candidate qualified"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>FREElink | Research Dashboard</title>
<style>
:root{{color-scheme:dark;--bg:#0b111c;--panel:#131e2e;--line:#29384d;--fg:#eaf0f9;--muted:#a9b8cc;--accent:#56ddbc}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 system-ui,sans-serif}}main{{max-width:1080px;margin:auto;padding:24px 16px 48px}}header{{border-bottom:1px solid var(--line);padding-bottom:20px}}h1{{font-size:clamp(28px,5vw,48px);margin:4px 0;letter-spacing:-.04em}}h2{{font-size:20px;margin:0 0 12px}}p{{margin:8px 0}}.eyebrow{{color:var(--accent);font-size:12px;letter-spacing:.16em;text-transform:uppercase}}.muted,small{{color:var(--muted)}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:12px;margin:20px 0}}.metric,section{{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:16px}}.metric strong{{display:block;font-size:30px;line-height:1.3;color:var(--accent)}}section{{margin:14px 0}}.scroll{{overflow-x:auto}}table{{width:100%;border-collapse:collapse;white-space:nowrap;font-size:13px}}th,td{{padding:9px 10px;text-align:left;border-bottom:1px solid var(--line)}}th{{color:var(--muted);font-weight:600}}a{{color:var(--accent)}}.notice{{border-left:3px solid #e9b86e;padding:10px 14px;background:#272317;border-radius:6px}}code{{overflow-wrap:anywhere}}details{{margin-top:12px}}summary{{cursor:pointer;color:var(--accent)}}footer{{margin-top:24px;color:var(--muted);font-size:12px}}
</style></head><body><main>
<header><div class="eyebrow">FREElink / V1.0 · Research lab</div><h1>Connectivity research</h1><p class="muted">Reproducible experiments · Offline simulation · Public, non-personal data</p><p class="notice"><strong>No independent Internet connection verified.</strong> This dashboard describes software experiments, not a working service, authorization, or field measurements.</p></header>
<div class="grid"><div class="metric"><small>Geometry passes</small><strong>{data['geometry_passes']}/{data['geometry_count']}</strong></div><div class="metric"><small>Transport evaluations</small><strong>{data['transport']['policy_evaluations']:,}</strong></div><div class="metric"><small>Scientist evaluations</small><strong>{s['policy_evaluations']:,}</strong></div><div class="metric"><small>Verified links</small><strong>0</strong></div></div>
<section><h2>Physical research</h2><p>Synthetic smooth-sea geometry: {data['geometry_passes']} passes out of {data['geometry_count']} cases. This is not a success probability.</p><p class="muted">Historical V0.2 public Alpine benchmark: 91 elevation values retrieved, 0/4 geometry passes. Not a coastal field survey. <a href="https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions/runs/46190038690">Evidence</a>.</p></section>
<section><h2>Technology comparison</h2><p class="muted">Ideal propagation RTT only; no measured Ping, bandwidth, coverage or costs.</p><div class="scroll"><table><thead><tr><th>Technology</th><th>Ideal RTT</th><th>Field readiness</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></section>
<section><h2>Transport experiments</h2><p class="muted">Paired fixed/adaptive results. Delay in abstract slots, conditional on delivery.</p><div class="scroll"><table><thead><tr><th>Loss</th><th>Outage slots</th><th>Delivery</th><th>Failed attempts</th><th>Mean delay</th></tr></thead><tbody>{''.join(transport)}</tbody></table></div></section>
<section><h2>Automated scientist</h2><p><strong>{esc(verdict)}</strong> · selected retry cap {s['selected_cap']}</p><p class="muted">Finite deterministic parameter search, not an LLM. Training cost weights are chosen assumptions. Held-out seeds are public after release.</p><details><summary>Training results (lower cost is better)</summary><div class="scroll"><table><thead><tr><th>Retry cap</th><th>Mean objective cost</th><th>Delivery</th></tr></thead><tbody>{''.join(candidates)}</tbody></table></div></details></section>
<section><h2>Decision gates</h2><p><strong>HOLD physical deployment.</strong> No verified zero-cost independent route. <a href="https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/blob/main/docs/feasibility-v10.md">V1.0 feasibility report</a>.</p><p>Unresolved: lawful individual eligibility, spectrum permission, authorized gateway, verified independence, hardware, budget and field trial. No deployment or transmission is attempted.</p><p><a href="https://github.com/premiumtechnologiessolutions-max/FREElink-Lab/actions">All research runs</a> · <a href="https://github.com/premiumtechnologiessolutions-max/FREElink-Lab">Repository</a></p></section>
<footer>Generated from simulation at revision <code>{esc(revision)}</code>. Public research only. No personal coordinates, external scripts, or tracking. Historical benchmark is explicitly labeled.</footer></main></body></html>"""

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,default=Path("site/index.html"))
    args=p.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(render(collect(),os.getenv("GITHUB_SHA","local")),encoding="utf-8")
    print(f"Dashboard generated: {args.output}; verified links: 0")
if __name__=="__main__":
    main()
