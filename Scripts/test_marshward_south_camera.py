"""Host checks for the sampled camera headings and swept segment geometry."""

import json
import math
import unittest
from unittest.mock import Mock

import validate_marshward_south_camera_unreal as camera
from validate_marshward_south_camera_unreal import LAYOUT, PITCHES, camera_center, stations


def segment_distance(point, start, end):
    """Distance from a synthetic point blocker to a finite sweep, including its ends."""
    axis = [b - a for a, b in zip(start, end)]
    along = sum((p - a) * d for p, a, d in zip(point, start, axis)) / math.dist(start, end)**2
    t = max(0, min(1, along))
    closest = [a + t * d for a, d in zip(start, axis)]
    return math.dist(point, closest)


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

    def test_corner_arcs_cross_the_yaw_wrap_without_taking_the_long_way(self):
        pivot = (2700, 0, 88)
        for pitch in PITCHES:
            for headings, sign in (((-90, -135, -180), -1), ((0, 45, 90), 1)):
                segments = list(camera.corner_sweeps(pivot, 450, 12, pitch, headings))
                self.assertEqual(len(segments), 18)
                for i, (start, end, radius) in enumerate(segments):
                    self.assertEqual(start, camera_center(pivot, 450, pitch, headings[0] + sign*5*i))
                    self.assertEqual(end, camera_center(pivot, 450, pitch, headings[0] + sign*5*(i+1)))
                    self.assertGreater(radius, 12)
                    self.assertLessEqual(radius, 12.5)
                    for step in range(11):
                        yaw = headings[0] + sign*(5*i + step/2)
                        point = camera_center(pivot, 450, pitch, yaw)
                        self.assertLessEqual(segment_distance(point, start, end) + 12, radius + 1e-9)

    def test_outer_grazing_obstacle_missed_by_radials_and_unpadded_chords(self):
        pivot = (2700, 0, 88)
        pitch = -10
        # Independently construct a point 11.9 cm outside the nominal arc.
        angle = math.radians(112.5)
        r = 450*math.cos(math.radians(10)) + 11.9
        point = (2700 - r*math.cos(angle), r*math.sin(angle), 88 + 450*math.sin(math.radians(10)))
        for yaw in stations(self.route)[1][3]:
            self.assertGreater(segment_distance(point, pivot, camera_center(pivot, 450, pitch, yaw)), 12)
        sweeps = list(camera.corner_sweeps(pivot, 450, 12, pitch, (-90, -135, 180)))
        distances = [segment_distance(point, a, b) for a, b, _ in sweeps]
        self.assertGreater(min(distances), 12)
        self.assertEqual([i for i, d in enumerate(distances) if d <= sweeps[i][2]], [4])

    def test_corner_sweeps_use_the_supplied_floor_pivot(self):
        pivot = (2712, -3, 88.2)
        segments = list(camera.corner_sweeps(pivot, 450, 12, -25, (0, 45, 90)))
        self.assertEqual(segments[0][0], camera_center(pivot, 450, -25, 0))
        self.assertEqual(segments[-1][1], camera_center(pivot, 450, -25, 90))

    def test_fault_on_last_reverse_sweep_is_not_counted_as_clear(self):
        calls = []

        def trace(start, end, radius):
            calls.append((start, end, radius))
            return "ThinPost" if len(calls) == 72 else None

        with self.assertRaisesRegex(AssertionError, r'pitch=-25.*segment=18.*ThinPost'):
            camera.check_corner((2700, 0, 88), 450, 12, trace, str)

    def test_missed_or_unrelated_blocker_cannot_pass_the_orbit_control(self):
        for hit in (None, "Marshward_SouthReturn"):
            trace = Mock(side_effect=[None, None, hit] + [None]*6)
            with self.subTest(hit=hit), self.assertRaisesRegex(AssertionError, "ArrivalMarker"):
                camera.check_orbit_control((-750, 650, 88), 450, 12, trace, str)

    def test_orbit_control_cannot_start_blocked(self):
        with self.assertRaisesRegex(AssertionError, "flanks blocked"):
            camera.check_orbit_control((-750, 650, 88), 450, 12, lambda *_: "Marshward_ArrivalMarker", str)

    def test_synthetic_marker_is_inside_the_turn_but_not_on_its_flanks(self):
        marker = (-750, 650, 88)

        def trace(start, end, radius):
            if segment_distance(marker, start, end) <= radius:
                return "Marshward_ArrivalMarker"

        camera.check_orbit_control(marker, 450, 12, trace, str)


if __name__ == "__main__":
    unittest.main()
