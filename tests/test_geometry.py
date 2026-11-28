import math
import unittest
from freelink.geometry import screen, radio_horizon_km

class GeometryTests(unittest.TestCase):
    def test_horizon_reference(self):
        self.assertAlmostEqual(radio_horizon_km(100), 41.22, delta=0.03)
    def test_zero_horizon(self):
        self.assertEqual(radio_horizon_km(0), 0)
    def test_low_endpoints_fail(self):
        self.assertFalse(screen(180, 150, 50, 5)["geometry_pass"])
    def test_short_path_pass(self):
        result = screen(1, 20, 20, 5)
        self.assertTrue(result["geometry_pass"])
        self.assertFalse(result["connectivity_verified"])
    def test_symmetric_geometry(self):
        a, b = screen(100, 150, 800, 5), screen(100, 800, 150, 5)
        self.assertAlmostEqual(a["min_60pct_fresnel_clearance_m"], b["min_60pct_fresnel_clearance_m"])
    def test_invalid(self):
        for args in [(0, 150, 500, 5), (180, -1, 500, 5), (180, 150, 500, 0), (math.nan, 1, 1, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                screen(*args)
    def test_sampling_convergence(self):
        a = screen(180, 150, 1500, 5, samples=1000)
        b = screen(180, 150, 1500, 5, samples=10000)
        self.assertAlmostEqual(a["min_60pct_fresnel_clearance_m"], b["min_60pct_fresnel_clearance_m"], delta=0.1)
