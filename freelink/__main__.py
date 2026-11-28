import argparse
import csv
import itertools
import json
from pathlib import Path
from .geometry import screen

def main():
    p = argparse.ArgumentParser(description="Finite, synthetic coastal geometry study")
    p.add_argument("--output", type=Path, default=Path("results/baseline.json"))
    args = p.parse_args()
    rows = [screen(180, 150, h, f, k) for h, f, k in itertools.product(
        (50, 200, 500, 1000, 1500, 2000), (2.4, 5, 10), (0.8, 1, 4/3, 2)
    )]
    report = {"model": "smooth sea geometry v0.1", "synthetic": True,
              "cases": len(rows), "geometry_passes": sum(r["geometry_pass"] for r in rows),
              "verified_links": 0, "scenarios": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    with args.output.with_suffix(".csv").open("w", newline="", encoding="utf-8") as out:
        w = csv.DictWriter(out, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"Scenarios: {len(rows)}; geometry passes: {report['geometry_passes']}; verified links: 0")

if __name__ == "__main__":
    main()
