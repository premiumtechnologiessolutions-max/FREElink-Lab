import unittest
from freelink.comparison import (satellite_slant_km, propagation_rtt_ms,
    bent_pipe_rtt_ms, assess, GATES, build_report)

class ComparisonTests(unittest.TestCase):
    def test_overhead(self):
        self.assertAlmostEqual(satellite_slant_km(550,90),550,places=6)
    def test_slant_increases(self):
        self.assertGreater(satellite_slant_km(550,20),satellite_slant_km(550,45))
    def test_geo_rtt(self):
        self.assertAlmostEqual(bent_pipe_rtt_ms(35786,90,90),477.48,delta=0.03)
    def test_leo_rtt(self):
        self.assertAlmostEqual(bent_pipe_rtt_ms(550,90,90),7.338,places=3)
    def test_terrestrial_rtt(self):
        self.assertAlmostEqual(propagation_rtt_ms(180),1.20083,places=4)
    def test_invalid(self):
        for h,e in [(0,20),(550,-1),(550,91),(550,float("nan"))]:
            with self.subTest(h=h,e=e),self.assertRaises(ValueError):
                satellite_slant_km(h,e)
    def test_gates_fail_closed(self):
        gates=dict.fromkeys(GATES,"yes")
        gates["authorized_gateway"]="unknown"
        self.assertFalse(assess(gates)["field_ready"])
        gates["authorized_gateway"]="yes"
        self.assertTrue(assess(gates)["field_ready"])
        with self.assertRaises(ValueError):
            assess({})
    def test_report_no_verified_links(self):
        r=build_report()
        self.assertEqual(r["verified_links"],0)
        self.assertTrue(all(not x["field_ready"] for x in r["options"]))
        self.assertEqual(r["options"][-1]["evidence_gates"]["individual_eligibility"],"no")
