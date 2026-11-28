import unittest
from freelink.transport import channel_trace,simulate,compare

class TransportTests(unittest.TestCase):
    def test_no_loss(self):
        for p in ("fixed","adaptive"):
            r=simulate([True]*10,[0,2,4],p)
            self.assertEqual(r["delivered"],3)
            self.assertEqual(r["attempts"],3)
            self.assertEqual(r["mean_delivery_delay_slots"],1)
    def test_total_outage(self):
        r=simulate([False]*20,[0,1],"adaptive")
        self.assertEqual(r["undelivered"],2)
        self.assertIsNone(r["mean_delivery_delay_slots"])
    def test_backoff_tradeoff(self):
        trace=[False]*8+[True]*12
        f=simulate(trace,[0],"fixed")
        a=simulate(trace,[0],"adaptive")
        self.assertLess(a["failed_attempts"],f["failed_attempts"])
        self.assertGreater(a["mean_delivery_delay_slots"],f["mean_delivery_delay_slots"])
    def test_seed_reproducible(self):
        self.assertEqual(channel_trace(4,100,.2,10,30),channel_trace(4,100,.2,10,30))
    def test_outage(self):
        self.assertEqual(channel_trace(0,5,0,1,4),(True,False,False,False,True))
    def test_accounting(self):
        for p in ("fixed","adaptive"):
            r=simulate(channel_trace(1,30,.3,4,10),range(20),p)
            self.assertEqual(r["offered"],r["delivered"]+r["undelivered"])
            self.assertEqual(r["attempts"],r["delivered"]+r["failed_attempts"])
    def test_empty(self):
        self.assertIsNone(simulate([True],[],"fixed")["delivery_fraction"])
    def test_invalid(self):
        with self.assertRaises(ValueError): simulate([True],[1],"fixed")
        with self.assertRaises(ValueError): channel_trace(0,10,1.1,0,0)
    def test_report(self):
        r=compare()
        self.assertEqual(r["paired_trials"],180)
        self.assertEqual(r["policy_evaluations"],360)
        self.assertEqual(len(r["groups"]),9)
        self.assertEqual(r["verified_links"],0)
