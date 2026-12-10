"""Numerical and failure-boundary checks for the independent teaching exercise."""
import math
import random
import unittest

from motion_transfer import Arm, distance, experiment, forward, inverse, track


class MotionTransferTests(unittest.TestCase):
    def test_known_geometry_and_angle_copy_error(self):
        source, target = Arm((0.6, 0.4)), Arm((0.45, 0.35))
        q = (math.pi / 2, -math.pi / 2)
        self.assertAlmostEqual(distance(forward(source, q), (0.4, 0.6)), 0)
        self.assertAlmostEqual(distance(forward(target, q), (0.35, 0.45)), 0)
        self.assertAlmostEqual(distance(forward(source, q), forward(target, q)), math.sqrt(0.025))

    def test_inverse_roundtrip_for_different_shapes_and_both_branches(self):
        rng = random.Random(23)
        for lengths in [(0.6, 0.4), (0.45, 0.35), (0.3, 0.2)]:
            arm = Arm(lengths)
            for _ in range(100):
                q = (rng.uniform(-math.pi, math.pi), rng.uniform(-math.pi, math.pi))
                point = forward(arm, q)
                result = inverse(arm, point, reference=q)
                self.assertLess(distance(point, forward(arm, result)), 1e-10)
                self.assertTrue(arm.allows(result))

    def test_rejects_inner_outer_and_joint_infeasibility(self):
        for arm, point in [(Arm((0.3, 0.2)), (0.4, 0.6)),
                           (Arm((0.45, 0.15)), (0.1, 0)),
                           (Arm((0.45, 0.35), ((-math.pi, math.pi), (-1.4, -1.1))), (0.4, 0.6))]:
            with self.assertRaises(ValueError): inverse(arm, point)
        for point in [(0.8, 0), (0.1, 0)]:
            arm = Arm((0.45, 0.35))
            self.assertLess(distance(forward(arm, inverse(arm, point)), point), 1e-10)

    def test_equivalent_angle_conventions_are_respected(self):
        arm = Arm((0.45, 0.35), ((2 * math.pi, 4 * math.pi), (-4 * math.pi, -2 * math.pi)))
        goal = (0.4, 0.6)
        q = inverse(arm, goal, reference=(3 * math.pi, -3 * math.pi))
        self.assertTrue(arm.allows(q))
        self.assertLess(distance(goal, forward(arm, q)), 1e-10)

    def test_rate_bounds_and_deadline_are_distinct_from_reachability(self):
        arm = Arm((0.45, 0.35)); goal = (0.4, 0.6)
        q = inverse(arm, goal, reference=(math.pi / 2, -math.pi / 2))
        for seconds in [1, 4]:
            result = track(arm, q, seconds)
            for before, after in zip(result['samples'], result['samples'][1:]):
                for a, b in zip(before['angles'], after['angles']):
                    self.assertLessEqual(abs(b - a), 0.05 + 1e-12)
            error = distance(result['samples'][-1]['endpoint'], goal)
            if seconds == 1: self.assertGreater(error, 0.1)
            else: self.assertLess(error, 1e-10)

    def test_changed_goal_remains_visible_in_report(self):
        report = experiment(); cases = {c['id']: c for c in report['cases']}
        scaled = cases['short_arm_scaled_goal']
        self.assertTrue(scaled['goal_changed'])
        self.assertLess(scaled['requested_goal_error'], 1e-10)
        self.assertGreater(scaled['original_goal_error'], 0.3)
        self.assertEqual(cases['short_arm_absolute_goal']['outcome'], 'rejected')

    def test_invalid_inputs_do_not_produce_commands(self):
        for lengths in [(0, 1), (math.nan, 1), (1,)]:
            with self.assertRaises(ValueError): Arm(lengths)
        for kwargs in [dict(dt=0), dict(duration=-1), dict(speeds=(math.inf, 1)), dict(duration=0.15)]:
            args = dict(duration=1); args.update(kwargs)
            with self.assertRaises(ValueError): track(Arm((1, 1)), (0, 0), **args)


if __name__ == '__main__': unittest.main()
