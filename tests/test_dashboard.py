import unittest
from freelink.dashboard import collect,render

class DashboardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=collect()
        cls.page=render(cls.data,"<revision>")
    def test_counts(self):
        self.assertEqual(self.data["geometry_count"],72)
        self.assertEqual(self.data["transport"]["policy_evaluations"],360)
        self.assertEqual(self.data["verified_links"],0)
    def test_safety_labels(self):
        self.assertIn("No independent Internet connection verified",self.page)
        self.assertIn("not a success probability",self.page)
        self.assertIn("Not a coastal field survey",self.page)
    def test_standalone(self):
        self.assertIn('name="viewport"',self.page)
        self.assertNotIn("<script",self.page)
        self.assertIn("&lt;revision&gt;",self.page)
