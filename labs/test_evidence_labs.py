import unittest

import evaluation
import improvement


class EvidenceTests(unittest.TestCase):
    def test_pooled_and_held_out_answer_different_questions(self):
        records = evaluation.headline_example()
        self.assertEqual(evaluation.score(records)["success_rate"], 0.8)
        held_out = [row for row in records if row.condition != "Familiar floor"]
        self.assertEqual(evaluation.score(held_out)["success_rate"], 0.6)

    def test_reset_errors_and_unknown_event_evidence_remain_visible(self):
        rows = (
            evaluation.Attempt("A", 0, "scene", 0, "pass"),
            evaluation.Attempt("A", 0, "scene", 1, "reset error", None),
        )
        result = evaluation.score(rows)
        self.assertEqual(result["success_rate"], 0.5)
        self.assertEqual(result["reset_errors"], 1)
        self.assertEqual(result["unknown_drop_evidence"], 1)
        with self.assertRaises(ValueError):
            evaluation.score(rows + rows)

    def test_pairing_does_not_drop_missing_trials(self):
        a = (evaluation.Attempt("A", 0, "scene", 0, "miss"),)
        b = (evaluation.Attempt("B", 0, "scene", 0, "pass"),)
        self.assertEqual(evaluation.paired_difference(a, b)["improved"], 1)
        with self.assertRaises(ValueError):
            evaluation.paired_difference(a, ())


class ProcedureTests(unittest.TestCase):
    def test_discovery_uses_development_conditions_only(self):
        self.assertFalse(set(improvement.DEV_GAINS) & set(improvement.LATER_GAINS))
        discovery = improvement.discover()
        self.assertEqual(discovery.probes, 96)
        self.assertEqual(discovery.rule, "Large probe")

    def test_later_comparison_matches_cost_and_exposes_a_counterexample(self):
        small, large = [improvement.later(rule) for rule in improvement.RULES]
        self.assertEqual(sum(t.probes for t in small), sum(t.probes for t in large))
        self.assertGreater(
            sum(sum(t.successes) for t in large), sum(sum(t.successes) for t in small)
        )
        a, b = [
            improvement.adapt(rule, 30, 0, noise=0, cap=12)
            for rule in improvement.RULES
        ]
        self.assertTrue(all(a.successes))
        self.assertFalse(any(b.successes))

    def test_probe_readings_change_fit_but_not_the_evaluation_world(self):
        quiet = improvement.adapt("Large probe", 24, 5, noise=0)
        noisy = improvement.adapt("Large probe", 24, 5)
        self.assertEqual(quiet.estimate, 24)
        self.assertNotEqual(quiet.estimate, noisy.estimate)
        self.assertEqual(quiet.true_gain, noisy.true_gain)
        self.assertEqual(quiet.probes, noisy.probes)


if __name__ == "__main__":
    unittest.main()
