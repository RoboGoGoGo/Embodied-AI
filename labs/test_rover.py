import unittest

from rover import compensate_for_delay, feedback, fixed_sequence, run


class RoverTests(unittest.TestCase):
    def test_chapter_one_cases(self):
        cases = [
            (fixed_sequence, 20, 0, 3, 0, True),
            (feedback, 20, 0, 3, 0, True),
            (fixed_sequence, 14, 0, 3, 18, False),
            (feedback, 14, 0, 5, 1.62, True),
            (feedback, 14, 4, 5, 5.26, False),
        ]
        for policy, gain, bias, moves, gap, success in cases:
            with self.subTest(policy=policy.__name__, gain=gain, bias=bias):
                trial = run(policy, gain=gain, bias=bias)
                self.assertEqual(trial.commands, moves)
                self.assertAlmostEqual(trial.final_gap, gap)
                self.assertEqual(trial.success, success)

    def test_delay_can_cause_overshoot(self):
        trial = run(feedback, delay=1)
        self.assertEqual(trial.final_gap, -20)
        self.assertFalse(trial.success)
        self.assertEqual(trial.trace[1].observation.captured_at, 0)
        self.assertEqual(trial.trace[1].observation.gap, 60)
        self.assertEqual(trial.trace[1].true_gap, 40)

    def test_delay_compensation_depends_on_the_motion_model(self):
        nominal = run(compensate_for_delay, delay=1)
        other_floor = run(compensate_for_delay, delay=1, gain=14)
        self.assertEqual(nominal.commands, 3)
        self.assertTrue(nominal.success)
        self.assertFalse(other_floor.success)

    def test_budget_and_decision_to_stop_are_distinct(self):
        self.assertEqual(run(feedback, budget=0).end, "budget reached")
        self.assertEqual(run(fixed_sequence).end, "policy stopped")


if __name__ == "__main__":
    unittest.main()
