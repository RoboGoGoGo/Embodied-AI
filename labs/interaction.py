"""Chapter 5 lab. Learn the same sorter with two reward definitions."""

import argparse
import random
from collections import defaultdict
from dataclasses import dataclass
from statistics import mean
from typing import Tuple

HORIZON = 6
DEFAULT_SEEDS = 12
CHECKPOINTS = (0, 20, 60, 120, 180, 240)
PROXY, COMPLETION = "Proximity reward", "Placement reward"
TRANSITIONS = {
    "start": {"approach": "near"},
    "near": {"hover": "near", "grasp": "holding"},
    "holding": {"wait": "holding", "carry": "over tray"},
    "over tray": {"wait": "over tray", "release": "placed"},
}


@dataclass(frozen=True)
class Trial:
    placed: bool
    reward: int
    actions: Tuple[str, ...]


@dataclass(frozen=True)
class Result:
    episodes: int
    success_rate: float
    mean_reward: float


def reward_for(next_state, objective):
    if objective == PROXY:
        return int(next_state in ("near", "holding"))
    if objective == COMPLETION:
        return int(next_state == "placed")
    raise ValueError(f"unknown reward {objective!r}")


def episode(q, objective, rng=None):
    """Greedy evaluation if rng is absent. Otherwise explore and update tabular Q."""
    state, score, actions_taken = "start", 0, []
    for remaining in range(HORIZON, 0, -1):
        actions = TRANSITIONS[state]
        if rng is not None and rng.random() < 0.25:
            action = rng.choice(tuple(actions))
        else:
            action = max(actions, key=lambda a: q.get((state, remaining, a), 0.0))
        next_state = actions[action]
        reward = reward_for(next_state, objective)
        terminal = next_state == "placed" or remaining == 1
        if rng is not None:
            future = (
                0.0
                if terminal
                else max(
                    q[next_state, remaining - 1, a] for a in TRANSITIONS[next_state]
                )
            )
            key = (state, remaining, action)
            q[key] += 0.3 * (reward + future - q[key])
        state = next_state
        score += reward
        actions_taken.append(action)
        if terminal:
            break
    # Task success is evaluated separately, even when the learner never sees it as a reward.
    return Trial(state == "placed", score, tuple(actions_taken))


def study(objective, seeds=DEFAULT_SEEDS, checkpoints=CHECKPOINTS):
    if (
        seeds < 1
        or not checkpoints
        or sorted(set(checkpoints)) != list(checkpoints)
        or checkpoints[0] < 0
    ):
        raise ValueError(
            "use positive seed counts and increasing, nonnegative checkpoints"
        )
    records = {n: [] for n in checkpoints}
    for seed in range(seeds):
        q, rng, previous = defaultdict(float), random.Random(seed), 0
        for n in checkpoints:
            for _ in range(n - previous):
                episode(q, objective, rng)
            records[n].append(episode(q, objective))
            previous = n
    return tuple(
        Result(
            n,
            mean(trial.placed for trial in trials),
            mean(trial.reward for trial in trials),
        )
        for n, trials in records.items()
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, default=DEFAULT_SEEDS)
    args = parser.parse_args()
    if args.seeds < 1:
        parser.error("use at least one seed")
    for objective in (PROXY, COMPLETION):
        print(objective)
        for result in study(objective, args.seeds):
            print(
                f"  {result.episodes:3d} training episodes  "
                f"{result.success_rate:5.0%} greedy policies place  "
                f"mean greedy return {result.mean_reward:.2f}"
            )


if __name__ == "__main__":
    main()
