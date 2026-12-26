import unittest
from model import Case, simulate

class Checks(unittest.TestCase):
    def test_baseline(self):
        r = simulate(Case())
        self.assertAlmostEqual(r['demand_W'],6)
        self.assertAlmostEqual(r['pv_W'],11.52)
        self.assertAlmostEqual(r['frame_kg'],.53568)
        self.assertEqual(r['releasable_g'],0)
    def test_no_supply(self):
        for c in (Case(sun_W_m2=0),Case(flow_m3_s=0),Case(ppm=0),Case(pressure_Pa=250)):
            self.assertEqual(simulate(c)['loaded_g'],0)
    def test_temperature(self):
        self.assertEqual(simulate(Case(source_C=84.9,available_W=5000))['releasable_g'],0)
        self.assertAlmostEqual(simulate(Case(source_C=85))['releasable_g'],.45*44.01)
    def test_capacity(self):
        r = simulate(Case(source_C=95,available_W=1000,load_h=10))
        self.assertAlmostEqual(r['releasable_g'],.8*44.01)
        self.assertEqual(r['remaining_g'],0)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            simulate(Case(fan_eff=0))
