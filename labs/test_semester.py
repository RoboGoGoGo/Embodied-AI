import copy
import math
import unittest
import semester


class SemesterLearningTests(unittest.TestCase):
    def test_neural_gradient_matches_independent_finite_difference(self):
        weights = [0.3, 0.1, 0.4, -0.05]
        pairs = [(0.0, 0.0), (0.5, 0.2), (1.0, 0.4)]
        _, gradient = semester.neural_loss_gradient(weights, pairs)
        for i, value in enumerate(gradient):
            plus, minus = list(weights), list(weights)
            plus[i] += 1e-6
            minus[i] -= 1e-6
            numeric = (
                semester.neural_loss_gradient(plus, pairs)[0]
                - semester.neural_loss_gradient(minus, pairs)[0]
            ) / 2e-6
            self.assertAlmostEqual(value, numeric, places=7)

    def test_terminal_target_omits_future_and_continuing_target_keeps_it(self):
        self.assertEqual(semester.td_target(1.0, 0.9, [], True), 1.0)
        self.assertAlmostEqual(semester.td_target(1.0, 0.9, [0.8, 0.2], False), 1.72)

    def test_trained_tables_are_evaluated_without_mutation(self):
        for seed in range(8):
            q = semester.train_q(seed)
            before = copy.deepcopy(q)
            self.assertTrue(all(row["success"] for row in semester.evaluate_q(q)))
            self.assertEqual(q, before)
            self.assertFalse(
                any(
                    row["success"]
                    for row in semester.evaluate_q(semester.train_q(seed, 1200, False))
                )
            )
            self.assertEqual(
                semester.export_q(q), semester.export_q(semester.train_q(seed))
            )

    def test_policy_gradient_improves_reference_objective_across_seeds(self):
        for seed in range(8):
            history = semester.policy_gradient(seed)
            self.assertLess(history[-1]["mean_action_squared_error"], 0.02)
            self.assertGreater(
                history[-1]["expected_stochastic_return"],
                history[0]["expected_stochastic_return"],
            )
            self.assertAlmostEqual(
                history[-1]["expected_stochastic_return"],
                -(history[-1]["mean_action_squared_error"] + 0.25**2),
            )

    def test_skill_program_does_not_carry_after_a_missed_grasp(self):
        self.assertTrue(semester.skill_trace()["success"])
        failure = semester.skill_trace(True)
        self.assertFalse(failure["success"])
        self.assertEqual(failure["trace"][-1]["action"], "lift")
        self.assertEqual(failure["trace"][-1]["status"], "blocked precondition")

    def test_projection_geometry_and_uncertainty_units(self):
        self.assertEqual(
            semester.project((0.1, 0.05, 1)), semester.project((0.2, 0.1, 2))
        )
        with self.assertRaises(ValueError):
            semester.project((0, 0, 0))
        x, y = semester.fk(0, math.pi / 2)
        self.assertAlmostEqual(x, 0.3)
        self.assertAlmostEqual(y, 0.2)
        estimate, variance = semester.fuse(0.30, 0.0004, 0.34, 0.0016)
        self.assertAlmostEqual(estimate, 0.308)
        self.assertAlmostEqual(variance, 0.00032)

    def test_reference_training_and_report_boundaries(self):
        self.assertLess(
            semester.fit_neural()[-1]["loss"], semester.fit_neural()[0]["loss"]
        )
        self.assertLess(semester.fit_linear()[-1]["loss"], 1e-12)
        with self.assertRaises(ValueError):
            semester.fit_gain([(0, 2)])
        with self.assertRaises(ValueError):
            semester.wilson(0, 0)
        low, high = semester.wilson(5, 8)
        self.assertLess(low, 5 / 8)
        self.assertGreater(high, 5 / 8)
        self.assertEqual(semester.scene(7), semester.scene(7))
        for week in range(1, 17):
            self.assertTrue(semester.reference(week))
