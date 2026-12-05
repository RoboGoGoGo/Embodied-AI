"""Chapter 4 lab. Compare nominal and recovery demonstrations at equal label counts."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from typing import Tuple

NOMINAL = ((0, "grasp"),) * 3
RECOVERY = ((-1, "left"), (0, "grasp"), (1, "right"))
MOVES = {"left": 1, "right": -1}  # Changes in block offset relative to the gripper.
SCENES = {"Taught range": (-1, 0, 1), "Larger shifts": (-2, 2)}


@dataclass(frozen=True)
class Trial:
    success: bool
    final_offset: int
    actions: Tuple[str, ...]


def fit(examples):
    """Use the most common action at each labeled offset, then nearest offset."""
    counts = defaultdict(Counter)
    for offset, action in examples:
        counts[offset][action] += 1
    if not counts:
        raise ValueError("provide at least one labeled observation")
    table = {offset: actions.most_common(1)[0][0] for offset, actions in counts.items()}

    def predict(offset):
        nearest = min(table, key=lambda seen: (abs(offset - seen), seen))
        return table[nearest]

    return predict


def run(policy, offset, budget):
    actions = []
    for _ in range(budget):
        action = policy(offset)
        actions.append(action)
        if action == "grasp":
            return Trial(offset == 0, offset, tuple(actions))
        offset += MOVES[action]
    return Trial(False, offset, tuple(actions))


def study(budgets=(2, 3)):
    return {
        (name, scene, budget): tuple(run(fit(examples), offset, budget) for offset in offsets)
        for name, examples in (("Nominal only", NOMINAL), ("With recovery", RECOVERY))
        for scene, offsets in SCENES.items()
        for budget in budgets
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, nargs="+", default=[2, 3])
    args = parser.parse_args()
    if any(budget < 1 for budget in args.budget):
        parser.error("budgets must be positive")
    for (name, scene, budget), trials in study(args.budget).items():
        print(
            f"{name:14}  {scene:13}  budget {budget}  "
            f"{sum(trial.success for trial in trials)}/{len(trials)} grasps"
        )
        for offset, trial in zip(SCENES[scene], trials):
            print(
                f"  start {offset:+d}  {' → '.join(trial.actions)}  "
                f"({'pass' if trial.success else 'miss'}, ends at {trial.final_offset:+d})"
            )


if __name__ == "__main__":
    main()
