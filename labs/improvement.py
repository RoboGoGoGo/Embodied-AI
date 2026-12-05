"""Chapter 10 lab: discover a probe rule, freeze it, and test later adaptation.

An arithmetic rover with noisy displacement readings, not a physical simulator.
Only the choice of calibration command is retained across tasks. Each target
model starts fresh. The nonlinear counterexample deliberately violates the
constant-gain model used during development.
"""

import random
from dataclasses import dataclass
from statistics import mean
from typing import Tuple

from planning import command_for, fit_gain

SOURCE_GAIN = 20.0
RULES = {"Small probe": 0.1, "Large probe": 1.0}
DEV_GAINS = (14.0, 26.0)
LATER_GAINS = (12.0, 16.0, 24.0, 28.0)
EVALUATION_GAPS = (6.0, 8.0, 10.0)
PROBES = 3
TOLERANCE = 0.5


@dataclass(frozen=True)
class Trial:
    rule: str
    true_gain: float
    estimate: float
    probes: int
    successes: Tuple[bool, ...]


@dataclass(frozen=True)
class Discovery:
    rule: str
    probes: int
    scores: Tuple[Tuple[str, float], ...]


def travel(gain, command, cap=None):
    distance = gain * command
    return distance if cap is None else min(distance, cap)


def adapt(rule, gain, seed, *, noise=2.0, cap=None):
    """Observe three training moves; the evaluator's true gain is not fitted directly."""
    command = RULES[rule]
    rng = random.Random(seed)
    samples = tuple(
        (command, travel(gain, command, cap) + rng.uniform(-noise, noise))
        for _ in range(PROBES)
    )
    try:
        estimate = fit_gain(samples)
    except ValueError:
        estimate = SOURCE_GAIN  # Reject an invalid fit; keep the parent model.
    successes = tuple(
        abs(gap - travel(gain, command_for(gap, estimate), cap)) <= TOLERANCE
        for gap in EVALUATION_GAPS
    )
    return Trial(rule, gain, estimate, PROBES, successes)


def discover(seeds=8):
    if seeds < 1:
        raise ValueError("use at least one development seed")
    scores = tuple(
        (
            rule,
            mean(
                success
                for gain in DEV_GAINS
                for seed in range(seeds)
                for success in adapt(rule, gain, seed).successes
            ),
        )
        for rule in RULES
    )
    # Candidate menu, tie break and development tasks are specified before evaluating.
    selected = max(scores, key=lambda row: row[1])[0]
    return Discovery(selected, len(RULES) * len(DEV_GAINS) * seeds * PROBES, scores)


def later(rule, seeds=12):
    if seeds < 1:
        raise ValueError("use at least one later seed")
    return tuple(
        adapt(rule, gain, 1000 + seed) for gain in LATER_GAINS for seed in range(seeds)
    )


def main():
    discovery = discover()
    print("Development only:", dict(discovery.scores))
    print(
        f"Retained rule: {discovery.rule}; discovery cost: {discovery.probes} calibration moves"
    )
    print("Each later candidate starts from gain 20; no target fit is carried over.")
    for rule in ("Small probe", discovery.rule):
        trials = later(rule)
        successes = tuple(success for trial in trials for success in trial.successes)
        print(
            f"{rule:12} later success {sum(successes)}/{len(successes)}; "
            f"adaptation moves {sum(trial.probes for trial in trials)}; "
            f"evaluation moves {len(successes)}"
        )
    frozen = tuple(
        abs(gap - gain * command_for(gap, SOURCE_GAIN)) <= TOLERANCE
        for gain in LATER_GAINS
        for _ in range(12)
        for gap in EVALUATION_GAPS
    )
    print(f"Frozen parent: {sum(frozen)}/{len(frozen)}; adaptation moves 0")
    print("Counterexample: travel saturates at 12 cm, gain 30, no sensor noise.")
    for rule in RULES:
        trial = adapt(rule, 30.0, 0, noise=0.0, cap=12.0)
        print(
            f"  {rule:12} fitted gain {trial.estimate:g}; success {sum(trial.successes)}/3"
        )
    print(
        "This tests one retained calibration choice on a toy task family, not open-ended RSI."
    )


if __name__ == "__main__":
    main()
