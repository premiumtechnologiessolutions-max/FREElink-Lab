"""Smooth-Earth screening; SI units internally."""
import math

EARTH_RADIUS_M = 6_371_000.0
LIGHT_SPEED_M_S = 299_792_458.0

def positive(value, name):
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")
    return value

def radio_horizon_km(height_m, k=4/3):
    if not math.isfinite(height_m) or height_m < 0:
        raise ValueError("height_m must be finite and nonnegative")
    return math.sqrt(2 * EARTH_RADIUS_M * positive(k, "k") * height_m) / 1000

def screen(distance_km, height_a_m, height_b_m, frequency_ghz, k=4/3, samples=1000):
    """Sample an ideal smooth sea path; 60% first Fresnel clearance heuristic."""
    d = positive(distance_km, "distance_km") * 1000
    f = positive(frequency_ghz, "frequency_ghz") * 1e9
    r = EARTH_RADIUS_M * positive(k, "k")
    horizon = radio_horizon_km(height_a_m, k) + radio_horizon_km(height_b_m, k)
    if not isinstance(samples, int) or samples < 2:
        raise ValueError("samples must be an integer >= 2")
    wavelength = LIGHT_SPEED_M_S / f
    minimum = math.inf
    min_los = math.inf
    for i in range(samples + 1):
        t = i / samples
        x = d * t
        bulge = x * (d - x) / (2 * r)
        clearance = height_a_m * (1 - t) + height_b_m * t - bulge
        fresnel = math.sqrt(wavelength * x * (d - x) / d)
        min_los = min(min_los, clearance)
        minimum = min(minimum, clearance - 0.6 * fresnel)
    return {
        "distance_km": distance_km, "height_a_m": height_a_m,
        "height_b_m": height_b_m, "frequency_ghz": frequency_ghz, "k": k,
        "horizon_km": horizon, "min_los_clearance_m": min_los,
        "min_60pct_fresnel_clearance_m": minimum,
        "geometry_pass": horizon >= distance_km and minimum >= 0,
        "connectivity_verified": False,
    }
