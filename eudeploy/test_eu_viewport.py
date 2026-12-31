import unittest
from eudeploy.eu_viewport import bounds_from_points, is_in_eu, clamp_to_eu, zoom_for_bounds


class TestEuViewport(unittest.TestCase):
    def test_bounds_from_points(self):
        b = bounds_from_points([(48.85, 2.35), (52.52, 13.40)])
        self.assertEqual(b, [[48.85, 2.35], [52.52, 13.40]])

    def test_inside_eu(self):
        self.assertTrue(is_in_eu([[48.0, 2.0], [52.0, 14.0]]))

    def test_outside_eu(self):
        self.assertFalse(is_in_eu([[40.0, -75.0], [42.0, -72.0]]))

    def test_clamp(self):
        self.assertEqual(clamp_to_eu([[10.0, -80.0], [80.0, 60.0]]), [[27.6, -31.3], [71.2, 45.0]])

    def test_zoom(self):
        self.assertEqual(zoom_for_bounds([[48.0, 2.0], [52.0, 14.0]], 1024), 6)
        self.assertEqual(zoom_for_bounds([[48.85, 2.35], [48.85, 2.35]]), 18)

    def test_inverted_raises(self):
        with self.assertRaises(ValueError):
            is_in_eu([[52.0, 2.0], [48.0, 14.0]])


if __name__ == "__main__":
    unittest.main()
