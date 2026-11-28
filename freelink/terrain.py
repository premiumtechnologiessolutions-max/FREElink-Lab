"""Terrain-aware screening on sampled profiles, not a field prediction."""
import math
from .geometry import EARTH_RADIUS_M, LIGHT_SPEED_M_S, positive

def free_space_loss_db(distance_km, frequency_ghz):
    d = positive(distance_km, "distance_km") * 1000
    f = positive(frequency_ghz, "frequency_ghz") * 1e9
    return 20 * math.log10(4 * math.pi * d * f / LIGHT_SPEED_M_S)

def terrain_screen(profile, antenna_a_m, antenna_b_m, frequency_ghz, k=4/3):
    """Profile is a sequence of (distance_km, surface_elevation_m)."""
    if len(profile) < 2 or profile[0][0] != 0:
        raise ValueError("profile must start at zero and have >=2 points")
    if any(not math.isfinite(x) or not math.isfinite(z) for x,z in profile):
        raise ValueError("non-finite profile")
    if any(b[0] <= a[0] for a,b in zip(profile, profile[1:])):
        raise ValueError("profile distances must strictly increase")
    d = positive(profile[-1][0], "distance_km") * 1000
    a = profile[0][1] + positive(antenna_a_m, "antenna_a_m")
    b = profile[-1][1] + positive(antenna_b_m, "antenna_b_m")
    wavelength = LIGHT_SPEED_M_S / (positive(frequency_ghz, "frequency_ghz") * 1e9)
    radius = EARTH_RADIUS_M * positive(k, "k")
    rows = []
    for km, elevation in profile:
        x = km*1000
        t = x/d
        bulge = x*(d-x)/(2*radius)
        clearance = a*(1-t) + b*t - elevation - bulge
        fresnel = math.sqrt(max(0, wavelength*x*(d-x)/d))
        rows.append((km, clearance, clearance-0.6*fresnel))
    min_row = min(rows, key=lambda row: row[2])
    return {"distance_km": d/1000, "k": k, "frequency_ghz": frequency_ghz,
            "sample_count": len(profile), "max_sample_gap_km": max(y[0]-x[0] for x,y in zip(profile, profile[1:])),
            "min_los_m": min(r[1] for r in rows), "min_fresnel_clearance_m": min_row[2],
            "sampled_geometry_pass": min_row[2] >= 0,
            "free_space_loss_db": free_space_loss_db(d/1000, frequency_ghz),
            "connectivity_verified": False, "availability_estimated": False}
