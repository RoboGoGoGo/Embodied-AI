"""Chapter 6 lab. Separate replanning from updating a rover motion model."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Trial:
    commands: Tuple[float, float]
    remaining: float
    gain_estimate: float


def fit_gain(samples):
    """Least-squares fit of distance = gain × command, through the origin."""
    samples = tuple(samples)
    squares = sum(command**2 for command, _ in samples)
    if not squares:
        raise ValueError("at least one command must be nonzero")
    gain = sum(command * travel for command, travel in samples) / squares
    if gain <= 0:
        raise ValueError("the fitted forward gain must be positive")
    return gain


def command_for(gap, gain):
    return max(0.0, min(1.0, gap / gain))


def compare(gap=18.0, actual_gain=10.0, samples=((0.5, 7.0), (1.0, 14.0))):
    if gap <= 0 or actual_gain <= 0:
        raise ValueError("use a positive starting gap and actual forward gain")
    nominal = fit_gain(samples)
    first = command_for(gap, nominal)
    measured_gap = gap - actual_gain * first
    updated = fit_gain(((first, gap - measured_gap),))
    plans = (
        ("Fixed plan", gap - nominal * first, nominal),
        ("Replan, fixed model", measured_gap, nominal),
        ("Replan, updated model", measured_gap, updated),
    )
    return {
        name: Trial((first, second), measured_gap - actual_gain * second, estimate)
        for name, inferred_gap, estimate in plans
        for second in (command_for(inferred_gap, estimate),)
    }


def main():
    for name, trial in compare().items():
        print(
            f"{name:22}  commands {trial.commands[0]:.3f}, {trial.commands[1]:.3f}  "
            f"final gap {trial.remaining:5.2f} cm  model {trial.gain_estimate:g} cm/full command"
        )
    conservative = command_for(6, 14)
    print(
        f"At a 6 cm gap, command {conservative:.3f} leaves "
        f"{6 - 14 * conservative:.2f}–{6 - 10 * conservative:.2f} cm "
        "if actual gain lies between 10 and 14 cm/full command."
    )


if __name__ == "__main__":
    main()
