"""Camera handedness, clipping and paired-mask controls without a Blender dependency."""

import json
import math
import unittest

from audit_marshward_marker_framing import LAYOUT, arrival_edge, basis, compare, local, pixel_window, poses


class MarkerFramingTests(unittest.TestCase):
    def test_front_detail_is_imported_on_positive_y_then_rotated(self):
        self.assertEqual(local((0, 62, 310), 0), (0, -62, 310))
        for actual, expected in zip(local((-62, 0, 310), 90), (0, -62, 310)):
            self.assertAlmostEqual(actual, expected)

    def test_south_down_axes(self):
        forward, right, up = basis(-30, -90)
        self.assertAlmostEqual(forward[1], -math.sqrt(.75))
        self.assertAlmostEqual(forward[2], -.5)
        self.assertAlmostEqual(right[0], 1)
        self.assertAlmostEqual(up[1], -.5)
        self.assertAlmostEqual(up[2], math.sqrt(.75))

    def test_grid_keeps_pivot_fixed_during_turn(self):
        frames = list(poses(json.loads(LAYOUT.read_text())))
        self.assertEqual(len(set(frames)), 20)
        for name, pitch, yaw, eye in frames:
            if name == "corner":
                for actual, axis, target in zip(eye, basis(pitch, yaw)[0], (2700, 0, 88)):
                    self.assertAlmostEqual(actual + 450*axis, target)

    def test_horizontal_gate_and_vertical_scale(self):
        # 90 degrees horizontal uses the same focal length vertically.
        self.assertEqual(pixel_window([(4, -5, 3), (4, -2, 1)], 16, 8),
                         (range(4), range(2)))
        self.assertFalse(pixel_window([(4, 5, 0), (4, 6, 1)], 16, 8)[0])
        self.assertFalse(pixel_window([(4, 0, 3), (4, 1, 4)], 16, 8)[1])

    def test_behind_is_not_mirrored_and_straddling_is_not_culled(self):
        self.assertFalse(pixel_window([(-8, 0, 0), (-1, 2, 2)], 16, 8)[0])
        self.assertEqual(pixel_window([(-8, 12, 6), (3, -9, 0)], 16, 8),
                         (range(16), range(8)))

    def test_corner_yaw_recomputes_eye_not_just_heading(self):
        # Bearing 101.31 degrees from south. Trailing eye adds 3.98 degrees
        # of reach beyond the 45-degree half-frame; pivot alone needs 57.
        role = ("ArrivalMarker", "Waymarker", (-4500, 900, 0), 0)
        self.assertEqual(arrival_edge([(0, 0, 0)], role, (0, 0, 0), 0), 53)
        self.assertIsNone(arrival_edge([(0, 0, 9000)], role, (0, 0, 0), 0))

    def test_empty_headings_exclude_the_entire_marker_envelopes(self):
        # Independent world-space control, including the 90-degree shoulder rotation.
        # Reject the entire box against ONE common plane, not each corner separately.
        layout = json.loads(LAYOUT.read_text())
        checks = 0
        for station, pitch, yaw, eye in poses(layout):
            if yaw not in (-90, -135, 0):
                continue
            forward, right, _ = basis(pitch, yaw)
            for name, kind, (x, y, z), angle in layout["kit"]:
                if kind != "Waymarker":
                    continue
                hx, hy = (90, 70) if angle == 0 else (70, 90)
                delta = (x - eye[0], y - eye[1], z + 260 - eye[2])
                # Maximum signed depth +/- right over a centered world AABB.
                extents = (hx, hy, 260)
                sides = [tuple(a + sign*b for a, b in zip(forward, right)) for sign in (-1, 1)]
                margin = min(sum(n*d + abs(n)*h for n, d, h in zip(side, delta, extents))
                             for side in sides)
                self.assertLess(margin, 0, (station, pitch, yaw, name))
                checks += 1
        self.assertEqual(checks, 30)

    def test_equal_area_does_not_hide_displacement_or_owner_change(self):
        a = {(0, 0): ("A", False), (1, 0): ("B", False)}
        b = {(1, 0): ("A", True), (2, 0): ("B", False)}
        self.assertEqual(compare(a, b), dict(greybox=2, carved=2, lost=1, gained=1, owner_changes=1))
