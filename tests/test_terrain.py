import unittest
from freelink.terrain import terrain_screen, free_space_loss_db
from freelink.dem_study import great_circle, parse_elevations

class TerrainTests(unittest.TestCase):
    def test_loss_reference(self):
        self.assertAlmostEqual(free_space_loss_db(1,1),92.45,places=2)
    def test_loss_doubling(self):
        self.assertAlmostEqual(free_space_loss_db(2,1)-free_space_loss_db(1,1),6.0206,places=4)
    def test_flat_path(self):
        self.assertTrue(terrain_screen([(0,0),(0.5,0),(1,0)],20,20,5)["sampled_geometry_pass"])
    def test_obstacle(self):
        result=terrain_screen([(0,0),(0.5,100),(1,0)],20,20,5)
        self.assertFalse(result["sampled_geometry_pass"])
        self.assertFalse(result["connectivity_verified"])
    def test_profile_validation(self):
        for profile in ([],[(1,0),(2,0)],[(0,0),(0,5)],[(0,0),(1,float("nan"))]):
            with self.subTest(profile=profile), self.assertRaises(ValueError):
                terrain_screen(profile,20,20,5)
    def test_great_circle(self):
        points=great_circle((0,0),(0,1),3)
        self.assertAlmostEqual(points[-1][0],111.195,places=2)
        self.assertAlmostEqual(points[1][2],0.5)
    def test_dem_response(self):
        self.assertEqual(parse_elevations({"elevation":[1,2]},2),[1,2])
        for payload in ({},{ "elevation":[None,2]},{"elevation":[1]}):
            with self.assertRaises(ValueError):
                parse_elevations(payload,2)
