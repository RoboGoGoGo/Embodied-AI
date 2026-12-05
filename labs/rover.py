"""One-dimensional rover from Chapters 1 and 2. Distances are in centimeters."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Callable, Optional, Tuple


@dataclass(frozen=True)
class Observation:
    gap: float
    captured_at: int


# Return a forward command in (0, 1], or None to stop. History is commands sent.
Policy = Callable[[Observation, Tuple[float, ...]], Optional[float]]


@dataclass(frozen=True)
class Decision:
    true_gap: float
    observation: Observation
    action: Optional[float]


@dataclass(frozen=True)
class Trial:
    final_gap: float
    commands: int
    end: str
    trace: Tuple[Decision, ...]

    @property
    def success(self):
        return abs(self.final_gap) <= 2.0


def fixed_sequence(observation, history):
    return 1.0 if len(history) < 3 else None


def feedback(observation, history):
    return None if observation.gap <= 2.0 else min(1.0, observation.gap / 20.0)


def compensate_for_delay(observation, history):
    """Project the observation forward using the nominal 20 cm command gain."""
    predicted_travel = 20.0 * sum(history[observation.captured_at :])
    estimate = Observation(observation.gap - predicted_travel, len(history))
    return feedback(estimate, history)


def run(policy: Policy, *, gain=20.0, bias=0.0, delay=0, budget=5):
    """Roll out a policy without giving it the evaluator's true gap."""
    if delay < 0 or budget < 0 or gain <= 0:
        raise ValueError("delay and budget must be nonnegative and gain must be positive")
    gaps = [60.0]
    commands = []
    trace = []
    end = "budget reached"
    for step in range(budget):
        captured_at = max(0, step - delay)
        observation = Observation(gaps[captured_at] - bias, captured_at)
        action = policy(observation, tuple(commands))
        trace.append(Decision(gaps[-1], observation, action))
        if action is None:
            end = "policy stopped"
            break
        if not 0.0 < action <= 1.0:
            raise ValueError("a movement command must be in (0, 1]")
        commands.append(action)
        gaps.append(gaps[-1] - gain * action)
    return Trial(gaps[-1], len(commands), end, tuple(trace))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", action="store_true", help="show each decision")
    args = parser.parse_args()
    cases = [
        ("floor 1, fixed", fixed_sequence, {}),
        ("floor 1, feedback", feedback, {}),
        ("floor 2, fixed", fixed_sequence, {"gain": 14.0}),
        ("floor 2, feedback", feedback, {"gain": 14.0}),
        ("floor 2, biased sensor", feedback, {"gain": 14.0, "bias": 4.0}),
        ("floor 1, one-step delay", feedback, {"delay": 1}),
        ("floor 1, delay compensated", compensate_for_delay, {"delay": 1}),
    ]
    for label, policy, options in cases:
        trial = run(policy, **options)
        outcome = "pass" if trial.success else "miss"
        print(
            f"{label:29} {outcome:4}  {trial.commands} moves  "
            f"signed gap {trial.final_gap:6.2f} cm  ({trial.end})"
        )
        if args.trace:
            for step, record in enumerate(trial.trace):
                obs = record.observation
                action = "stop" if record.action is None else f"{record.action:.3f}"
                print(
                    f"  step {step}  read {obs.gap:6.2f} cm from step {obs.captured_at}  "
                    f"true gap {record.true_gap:6.2f} cm  command {action}"
                )


if __name__ == "__main__":
    main()
