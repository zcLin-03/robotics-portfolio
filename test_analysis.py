"""Run with python -m unittest -v in the repository root."""
import unittest

from analyze import (drop_points, hit_segments, intersects, placement, read_json,
                     read_rows, summarize)


class GeometryTests(unittest.TestCase):
    def hits(self, start, end, margin=0):
        return intersects(start, end, (0, 0), (1, 1), margin)

    def test_between_samples(self):
        self.assertTrue(self.hits((-2, 0), (2, 0)))
        self.assertTrue(self.hits((2, 0), (-2, 0)))

    def test_parallel_and_touch(self):
        self.assertTrue(self.hits((-2, 1), (2, 1)))
        self.assertFalse(self.hits((-2, 1.1), (2, 1.1)))
        self.assertTrue(self.hits((-2, 1.1), (2, 1.1), .11))

    def test_stationary_and_corner(self):
        self.assertTrue(self.hits((1, 1), (1, 1)))
        self.assertFalse(self.hits((2, 2), (2, 2)))
        self.assertTrue(self.hits((-2, 0), (0, 2)))

    def test_seed_314(self):
        trace = read_json("trace.json")
        self.assertEqual(hit_segments(trace, "plan"), [])
        self.assertEqual(hit_segments(trace, "execution"), list(range(55, 63)))


class ResultTests(unittest.TestCase):
    def test_test_cohort(self):
        rows = [r for r in read_rows("planning.csv") if r["group"] == "new50"]
        self.assertEqual(sorted(int(r["environment_seed"]) for r in rows), list(range(300, 350)))
        s = summarize(rows)
        self.assertEqual((s["requests"], s["executed"], s["rejected"]), (50, 48, 2))
        self.assertEqual(s["reached"], (50, 48))
        self.assertEqual(s["plans_in_buffer"], (3, 0))
        self.assertEqual(s["runs_in_buffer"], (6, 2))

    def test_rejected_has_no_execution(self):
        for r in read_rows("planning.csv"):
            if r["rejected"] == "True":
                self.assertEqual(r["filtered_execution_radius_clearance_violation"], "")
                self.assertEqual(r["filtered_success"], "False")

    def test_block_poses(self):
        data = read_json("placement.json")
        for color in ("blue", "red"):
            block = data[color]
            error, lift = placement(block)
            self.assertAlmostEqual(error, 1000 * block["final_xy_error_m"])
            self.assertAlmostEqual(lift, 1000 * block["lift_above_initial_m"])
            self.assertTrue(block["center_inside_color_region"])
            self.assertEqual(block["final_2s_position_range_m"], [0, 0, 0])

    def test_ablation(self):
        for dataset, expected in (("MTDC", 3.6), ("DRPD", 3.5)):
            drops = drop_points(dataset)
            self.assertEqual(drops["without MSRCR"], expected)
            self.assertEqual(max(drops.values()), expected)

