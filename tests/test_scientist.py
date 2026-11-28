import unittest
from freelink.scientist import (TRAIN_SEEDS,HOLDOUT_SEEDS,STRESS_SEEDS,evaluate,select,paired_summary,run)

class ScientistTests(unittest.TestCase):
    def test_disjoint(self):
        self.assertEqual(len(set(TRAIN_SEEDS+HOLDOUT_SEEDS+STRESS_SEEDS)),80)
    def test_clean(self):
        r=evaluate(1,[1],[(0,0)])
        self.assertAlmostEqual(r["mean_cost"],0.1)
        self.assertEqual(r["mean_delivery"],1)
    def test_total_loss_penalized(self):
        r=evaluate(16,[1],[(1,0)])
        self.assertGreaterEqual(r["mean_cost"],600)
        self.assertEqual(r["mean_delivery"],0)
    def test_selection_tie(self):
        self.assertEqual(select([{"cap":4,"mean_cost":1},{"cap":2,"mean_cost":1}]),2)
    def test_pairing(self):
        a=evaluate(1,[1,2],[(0.1,30)])
        self.assertEqual(paired_summary(a,a)["mean_cost_delta"],0)
        with self.assertRaises(ValueError):
            paired_summary(a,evaluate(1,[2,1],[(0.1,30)]))
    def test_report(self):
        r=run()
        self.assertEqual(r["verified_links"],0)
        self.assertEqual(len(r["training"]),10)
        self.assertIn(r["selected_cap"],[x["cap"] for x in r["training"]])
        self.assertEqual(r["selected_cap"],select(r["training"]))
        self.assertEqual(set(r["evaluation"]),{"holdout","stress"})
        self.assertGreaterEqual(r["policy_evaluations"],3600)
