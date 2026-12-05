import unittest
from collections import defaultdict
from fractions import Fraction

import imitation
import interaction
import planning
import transfer


class ImitationTests(unittest.TestCase):
    def test_label_counts_are_matched_but_coverage_is_not(self):
        self.assertEqual(len(imitation.NOMINAL), len(imitation.RECOVERY))
        results = imitation.study()
        self.assertEqual(
            sum(t.success for t in results["Nominal only", "Taught range", 2]), 1
        )
        self.assertTrue(
            all(t.success for t in results["With recovery", "Taught range", 2])
        )

    def test_larger_offsets_require_two_moves_before_grasping(self):
        policy = imitation.fit(imitation.RECOVERY)
        timeout = imitation.run(policy, -2, 2)
        self.assertEqual(timeout.final_offset, 0)
        self.assertFalse(timeout.success)
        self.assertEqual(
            imitation.run(policy, -2, 3).actions, ("left", "left", "grasp")
        )
        self.assertTrue(imitation.run(policy, 2, 3).success)


class InteractionTests(unittest.TestCase):
    def test_toy_examples_have_same_outcome_but_different_rewards(self):
        grasp_path = {
            ("near", 5, "grasp"): 1.0,
            ("holding", 4, "carry"): 1.0,
            ("over tray", 3, "release"): 1.0,
        }
        self.assertEqual(interaction.episode({}, interaction.PROXY).reward, 6)
        proxy = interaction.episode(grasp_path, interaction.PROXY)
        placement = interaction.episode(grasp_path, interaction.COMPLETION)
        self.assertEqual(proxy.actions, placement.actions)
        self.assertTrue(proxy.placed and placement.placed)
        self.assertEqual((proxy.reward, placement.reward), (2, 1))

    def test_greedy_evaluation_does_not_train(self):
        q = defaultdict(float)
        interaction.episode(q, interaction.COMPLETION)
        self.assertFalse(q)

    def test_training_improves_only_the_reward_aligned_policy_in_this_study(self):
        proxy = interaction.study(interaction.PROXY)
        aligned = interaction.study(interaction.COMPLETION)
        self.assertEqual((proxy[-1].success_rate, proxy[-1].mean_reward), (0, 6))
        self.assertEqual(aligned[0].success_rate, 0)
        self.assertGreaterEqual(aligned[-1].success_rate, 0.75)


class PlanningAndTransferTests(unittest.TestCase):
    def test_changed_floor_matches_chapter_six(self):
        trials = planning.compare()
        self.assertEqual(planning.fit_gain(((0.5, 7), (1, 14))), 14)
        self.assertAlmostEqual(trials["Fixed plan"].remaining, Fraction(36, 7))
        self.assertAlmostEqual(trials["Replan, fixed model"].remaining, Fraction(16, 7))
        self.assertAlmostEqual(trials["Replan, updated model"].remaining, 0)

    def test_conservative_plan_for_two_gain_bounds(self):
        command = planning.command_for(6, 14)
        self.assertAlmostEqual(6 - 14 * command, 0)
        self.assertLessEqual(6 - 10 * command, 2)

    def test_compare_source_retention_at_the_same_probe_cost(self):
        rows = transfer.study()
        self.assertEqual(
            [(r.probes, sum(r.source), sum(r.target)) for r in rows],
            [(0, 6, 1), (1, 1, 6), (1, 6, 6)],
        )
        self.assertNotIn(transfer.TARGET_PROBE_START, transfer.EVALUATION_GAPS)


if __name__ == "__main__":
    unittest.main()
