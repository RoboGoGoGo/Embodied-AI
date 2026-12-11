"""Check analytic fusion against independent limits and generated evidence."""
import math
import unittest

from sensor_fusion import experiment, fuse_pair


class SensorFusionTests(unittest.TestCase):
    def test_independent_reference_and_equal_sensor_limit(self):
        result = fuse_pair(0.30, 0.34, 0.02 ** 2, 0.04 ** 2)
        self.assertAlmostEqual(result['estimate_m'], 0.308)
        self.assertAlmostEqual(result['variance_m2'], 0.00032)
        self.assertAlmostEqual(fuse_pair(0.3, 0.34, 0.0025, 0.0025, 0.0016)['variance_m2'], 0.00205)

    def test_reordering_and_shared_translation_preserve_the_physical_estimate(self):
        a = fuse_pair(0.30, 0.34, 0.0004, 0.0016, 0.0001)
        b = fuse_pair(0.34, 0.30, 0.0016, 0.0004, 0.0001)
        c = fuse_pair(1.30, 1.34, 0.0004, 0.0016, 0.0001)
        self.assertAlmostEqual(a['estimate_m'], b['estimate_m'])
        self.assertAlmostEqual(c['estimate_m'] - a['estimate_m'], 1)
        self.assertAlmostEqual(a['variance_m2'], c['variance_m2'])

    def test_invalid_uncertainty_is_rejected(self):
        for values in [(0, 0, 0, 1, 0), (0, 0, 1, 1, 1), (0, 0, 1, 1, -2),
                       (math.nan, 0, 1, 1, 0), (0, 0, 1, math.inf, 0)]:
            with self.assertRaises(ValueError):
                fuse_pair(*values)

    def test_correlated_trials_expose_overconfidence_and_shared_bias(self):
        report = experiment(17, 4000)
        naive = report['cases']['independence_assumed']
        aware = report['cases']['correlation_modelled']
        biased = report['cases']['unmodelled_fixed_bias']
        corrected = report['cases']['supplied_bias_corrected']
        self.assertAlmostEqual(naive['rmse_m'], aware['rmse_m'])
        self.assertLess(naive['coverage_95'], aware['coverage_95'] - 0.05)
        self.assertTrue(0.93 < aware['coverage_95'] < 0.97)
        self.assertTrue(0.9 < aware['mean_squared_standardized_error'] < 1.1)
        self.assertGreater(biased['rmse_m'], aware['rmse_m'] * 1.5)
        self.assertLess(biased['coverage_95'], aware['coverage_95'] - 0.2)
        self.assertAlmostEqual(aware['rmse_m'], corrected['rmse_m'])
        self.assertEqual(len(aware['errors_m']), 4000)
        self.assertEqual(report, experiment(17, 4000))


if __name__ == '__main__':
    unittest.main()
