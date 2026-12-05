"""Host checks for the sampled camera headings and swept segment geometry."""

import json
import math
import unittest

from validate_marshward_south_camera_unreal import LAYOUT, PITCHES, camera_center, stations


class SouthCameraTests(unittest.TestCase):
    def setUp(self):
        self.route = json.loads(LAYOUT.read_text())["route"]

    def test_stations_cover_both_legs_and_supported_corner(self):
        self.assertEqual(stations(self.route), (
            ("east_return", (2700, 700, 0), "Marshward_EastReturn", (-90, 90)),
            ("corner", (2700, 0, 0), "Marshward_SouthReturn", (-90, -135, 180, 0, 45, 90)),
            ("south_connector", (2200, 0, 0), "Marshward_SouthReturn", (180, 0)),
        ))

    def test_samples_include_twenty_unique_directional_poses(self):
        poses = [(name, pitch, yaw) for name, _, _, headings in stations(self.route)
                 for pitch in PITCHES for yaw in headings]
        self.assertEqual(PITCHES, (-10, -25))
        self.assertEqual(len(poses), 20)
        self.assertEqual(len(set(poses)), 20)

    def test_rejects_misaligned_elevated_or_short_route_tails(self):
        for route in (
            [[2800, 6400, 0], [2700, 0, 0], [0, 0, 0]],
            [[2700, 6400, 120], [2700, 0, 0], [0, 0, 0]],
            [[2700, 6400, 0], [2700, 0, 0], [2200, 0, 0]],
        ):
            with self.subTest(route=route), self.assertRaises(ValueError):
                stations(route)

    def test_horizontal_control_runs_behind_forward_axis(self):
        self.assertEqual(camera_center((-450, 650, 88), 450, 0, 0), (-900, 650, 88))

    def test_downward_view_raises_camera_and_keeps_exact_arm_length(self):
        pivot = (2700, 0, 88)
        south = camera_center(pivot, 450, -25, -90)
        north = camera_center(pivot, 450, -25, 90)
        self.assertGreater(south[1], pivot[1])
        self.assertLess(north[1], pivot[1])
        self.assertGreater(south[2], pivot[2])
        self.assertAlmostEqual(south[2], north[2])
        self.assertAlmostEqual(math.dist(pivot, south), 450)
        self.assertAlmostEqual(math.dist(pivot, north), 450)


if __name__ == "__main__":
    unittest.main()
