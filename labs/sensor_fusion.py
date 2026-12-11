"""A paired, standard-library experiment about correlated robot observations.

All positions/noise are authored scalar data. This is an uncertainty calculation,
not image processing, a calibrated robot interface, or a state-estimation filter.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import random


def fuse_pair(z1, z2, variance1, variance2, covariance=0.0):
    """Minimum-variance unbiased linear estimate for a known positive-definite R."""
    values = (z1, z2, variance1, variance2, covariance)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("Readings and covariance entries must be finite")
    if variance1 <= 0 or variance2 <= 0:
        raise ValueError("Measurement variances must be positive")
    determinant = variance1 * variance2 - covariance ** 2
    if determinant <= 0:
        raise ValueError("Measurement covariance must be positive definite")
    denominator = variance1 + variance2 - 2 * covariance
    weight1 = (variance2 - covariance) / denominator
    weight2 = (variance1 - covariance) / denominator
    return {
        "estimate_m": weight1 * z1 + weight2 * z2,
        "variance_m2": determinant / denominator,
        "weights": [weight1, weight2],
    }


def summarize(errors, declared_variance):
    standard_deviation = math.sqrt(declared_variance)
    return {
        "mean_error_m": sum(errors) / len(errors),
        "rmse_m": math.sqrt(sum(e * e for e in errors) / len(errors)),
        "declared_standard_deviation_m": standard_deviation,
        "coverage_95": sum(abs(e) <= 1.96 * standard_deviation for e in errors) / len(errors),
        "mean_squared_standardized_error": sum(e * e / declared_variance for e in errors) / len(errors),
        "errors_m": errors,
    }


def experiment(seed=0, trials=5000):
    if isinstance(trials, bool) or not isinstance(trials, int) or trials < 2:
        raise ValueError("Use at least two independent trials")
    rng = random.Random(seed)
    shared_std, independent_std, bias = 0.04, 0.03, 0.08
    variance = shared_std ** 2 + independent_std ** 2
    covariance = shared_std ** 2
    naive_variance = variance / 2
    aware_variance = (variance + covariance) / 2
    errors = {key: [] for key in ["independence_assumed", "correlation_modelled",
                                  "unmodelled_fixed_bias", "supplied_bias_corrected"]}
    examples = []
    for _ in range(trials):
        # Truth is used by the generator/evaluator, never passed to fuse_pair.
        truth = rng.uniform(0.2, 0.8)
        shared = rng.gauss(0, shared_std)
        z1 = truth + shared + rng.gauss(0, independent_std)
        z2 = truth + shared + rng.gauss(0, independent_std)
        naive = fuse_pair(z1, z2, variance, variance)
        aware = fuse_pair(z1, z2, variance, variance, covariance)
        biased = fuse_pair(z1 + bias, z2 + bias, variance, variance, covariance)
        corrected = fuse_pair(z1 + bias - bias, z2 + bias - bias,
                              variance, variance, covariance)
        for key, candidate in zip(errors, [naive, aware, biased, corrected]):
            errors[key].append(candidate["estimate_m"] - truth)
        if len(examples) < 5:
            examples.append({"evaluator_truth_m": truth, "unbiased_readings_m": [z1, z2],
                             "biased_readings_m": [z1 + bias, z2 + bias]})
    return {
        "schema_version": 1,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": seed,
        "trials": trials,
        "scope": "Independent synthetic scalar-position trials; no image perception, robot physics or learned calibration.",
        "conditions": {"shared_noise_std_m": shared_std, "independent_noise_std_m": independent_std,
                       "measurement_variance_m2": variance, "cross_covariance_m2": covariance,
                       "correlation": covariance / variance, "fixed_bias_m": bias,
                       "bias_correction": "Known supplied bias; not estimated from observations"},
        "cases": {key: summarize(value, naive_variance if key == "independence_assumed" else aware_variance)
                  for key, value in errors.items()},
        "first_trials": examples,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--trials", type=int, default=5000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output exists; choose a new path to preserve the earlier experiment")
    if args.trials < 2:
        parser.error("Use at least two independent trials")
    report = experiment(args.seed, args.trials)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x") as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write("\n")
    for label, result in report["cases"].items():
        print("{}: RMSE={:.4f} m; declared std={:.4f} m; 95% coverage={:.3f}".format(
            label, result["rmse_m"], result["declared_standard_deviation_m"], result["coverage_95"]))
    print("Retained all scalar errors, conditions and source identity in", args.output)


if __name__ == "__main__":
    main()
