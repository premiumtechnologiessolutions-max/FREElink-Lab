"""One bounded, non-commercial public DEM benchmark; never uses private sites."""
import argparse
import datetime
import json
import math
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
from .geometry import EARTH_RADIUS_M
from .terrain import terrain_screen

ENDPOINT = "https://api.open-meteo.com/v1/elevation"
ATTRIBUTION = "Copernicus DEM GLO-90 (2021), via Open-Meteo; https://doi.org/10.5270/ESA-c5d3d65"
# Generic European mountain benchmark, not a proposed telecom station.
START = (46.4, 8.0)
END = (46.8, 8.4)

def great_circle(start, end, n=91):
    if not 2 <= n <= 100:
        raise ValueError("sample count must be 2..100")
    def unit(p):
        lat, lon = map(math.radians, p)
        return (math.cos(lat)*math.cos(lon), math.cos(lat)*math.sin(lon), math.sin(lat))
    a,b = unit(start),unit(end)
    angle = math.acos(max(-1,min(1,sum(x*y for x,y in zip(a,b)))))
    if angle < 1e-8 or math.pi-angle < 1e-8:
        raise ValueError("degenerate path")
    result=[]
    for i in range(n):
        t=i/(n-1)
        v=[(math.sin((1-t)*angle)*x+math.sin(t*angle)*y)/math.sin(angle) for x,y in zip(a,b)]
        lat=math.degrees(math.atan2(v[2], math.hypot(v[0],v[1])))
        lon=math.degrees(math.atan2(v[1],v[0]))
        result.append((EARTH_RADIUS_M*angle*t/1000,lat,lon))
    return result

def parse_elevations(payload, n):
    values=payload.get("elevation")
    if not isinstance(values,list) or len(values)!=n or any(
        isinstance(z,bool) or not isinstance(z,(int,float)) or not math.isfinite(z) for z in values):
        raise ValueError("invalid or missing DEM elevations")
    return values

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output", type=Path, default=Path("results/dem.json"))
    args=p.parse_args()
    coords=great_circle(START,END)
    query=urlencode({"latitude":",".join(f"{x[1]:.6f}" for x in coords),
                     "longitude":",".join(f"{x[2]:.6f}" for x in coords)})
    with urlopen(ENDPOINT+"?"+query, timeout=30) as response:
        values=parse_elevations(json.load(response),len(coords))
    profile=[(x[0],z) for x,z in zip(coords,values)]
    cases=[terrain_screen(profile,20,20,5,k) for k in (0.8,1,4/3,2)]
    report={"benchmark":"public Alpine region; not an actual link or home site",
            "source":ATTRIBUTION,"source_url":"https://open-meteo.com/en/docs/elevation-api",
            "retrieved_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "sampled_profile":[{"distance_km":x[0],"latitude":x[1],"longitude":x[2],"surface_elevation_m":z} for x,z in zip(coords,values)],
            "scenarios":cases,"verified_links":0,
            "limitations":"Sparse samples can miss obstacles; no measured weather, field validation, or authorized gateway."}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(f"DEM samples: {len(values)}; sampled geometry passes: {sum(c['sampled_geometry_pass'] for c in cases)} / {len(cases)}; verified links: 0")

if __name__=="__main__":
    main()
