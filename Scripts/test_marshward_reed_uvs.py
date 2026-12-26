"""Host controls for positive-area UV intersections and seam ownership."""

import math
import unittest

from audit_marshward_reed_uvs import analyze, require_clean


A = ((0, 0), (1, 0), (0, 1))
B = ((1, 0), (1, 1), (0, 1))


class ReedUVTests(unittest.TestCase):
    def test_shared_diagonal_is_one_island_not_an_overlap(self):
        report = analyze([((0, 1, 2), A), ((1, 3, 2), B)])
        require_clean(report)
        self.assertEqual(report["islands"], 1)
        self.assertEqual(report["area_sum"], 1)

    def test_disconnected_geometry_touching_an_edge_or_corner_stays_separate(self):
        for other in (B, ((1, 0), (1, 1), (.75, .5))):
            with self.subTest(other=other):
                result = analyze([((0, 1, 2), A), ((3, 4, 5), other)])
                self.assertEqual(result["islands"], 2)
                require_clean(result)

    def test_shared_mesh_edge_with_split_uvs_is_a_seam(self):
        other = ((1, .25), (1, 1), (.25, 1))
        result = analyze([((0, 1, 2), A), ((1, 3, 2), other)])
        self.assertEqual(result["islands"], 2)
        require_clean(result)

    def test_full_stack_even_with_reversed_winding(self):
        for other in (A, A[::-1]):
            result = analyze([((0, 1, 2), A), ((3, 4, 5), other)])
            self.assertEqual(result["stacks"], 1)
            self.assertEqual(result["between_islands"], 1)
            with self.assertRaisesRegex(ValueError, "overlap"):
                require_clean(result)

    def test_fold_across_shared_edge_is_not_skipped(self):
        result = analyze([((0, 1, 2), A), ((1, 0, 3), ((1, 0), (0, 0), (.25, .25)))])
        self.assertEqual(result["within_islands"], 1)
        self.assertEqual(result["stacks"], 0)
        with self.assertRaisesRegex(ValueError, "overlap"):
            require_clean(result)

    def test_crossing_without_any_corner_inside(self):
        first = ((0, .25), (1, .25), (.5, 1))
        other = ((0, .75), (1, .75), (.5, 0))
        result = analyze([((0, 1, 2), first), ((3, 4, 5), other)])
        self.assertEqual(result["examples"], [(0, 1)])
        with self.assertRaisesRegex(ValueError, "overlap"):
            require_clean(result)

    def test_nonintersecting_triangles_with_overlapping_bounds(self):
        require_clean(analyze([((0, 1, 2), A), ((3, 4, 5), ((.6, .6), (.6, .9), (.9, .6)))]))

    def test_crossing_containment_and_one_float_step_intrusion(self):
        for other in (((.1, .1), (.1, .2), (.2, .1)),
                      ((.2, .9), (.9, .2), (.3, .3)),
                      ((1, 0), (1, 1), (0, math.nextafter(1., 0.)))):
            with self.subTest(other=other):
                result = analyze([((0, 1, 2), A), ((3, 4, 5), other)])
                self.assertEqual(result["between_islands"], 1)
                with self.assertRaisesRegex(ValueError, "overlap"):
                    require_clean(result)

    def test_degenerate_and_invalid_coordinates_fail_closed(self):
        for uv in (((0, 0), (.3, .3), (.5, .5)), ((0, 0), (0, 0), (1, 1)),
                   ((0, 0), (1, 0), (math.nan, 1)), ((0, 0), (1, 0), (1, 1.01))):
            with self.subTest(uv=uv), self.assertRaises(ValueError):
                require_clean(analyze([((0, 1, 2), uv)]))


if __name__ == "__main__":
    unittest.main()
