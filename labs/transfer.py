"""Chapters 8–10 lab. Evaluate a new rover and retest the original after adaptation."""

from dataclasses import dataclass
from typing import Tuple

from planning import command_for, fit_gain

GAINS = {"Source rover": 20.0, "Target rover": 26.0}
EVALUATION_GAPS = (6.0, 10.0, 12.0, 14.0, 16.0, 18.0)
TARGET_PROBE_START = 60.0


@dataclass(frozen=True)
class Result:
    method: str
    probes: int
    source: Tuple[bool, ...]
    target: Tuple[bool, ...]


def evaluate(true_gain, estimated_gain):
    return tuple(
        abs(gap - true_gain * command_for(gap, estimated_gain)) <= 2
        for gap in EVALUATION_GAPS
    )


def study():
    source, target = GAINS.values()
    # One target interaction, outside the evaluation starts. Perfect range observations.
    before, after = TARGET_PROBE_START, TARGET_PROBE_START - target
    target_fit = fit_gain(((1.0, before - after),))
    return (
        Result(
            "Source model only", 0, evaluate(source, source), evaluate(target, source)
        ),
        Result(
            "Overwrite gain",
            1,
            evaluate(source, target_fit),
            evaluate(target, target_fit),
        ),
        Result(
            "Keep both gains", 1, evaluate(source, source), evaluate(target, target_fit)
        ),
    )


def main():
    print(
        f"Evaluation starts (cm) {EVALUATION_GAPS}. One command per trial, ±2 cm tolerance."
    )
    for row in study():
        print(
            f"{row.method:18}  target probes {row.probes}  "
            f"source {sum(row.source)}/{len(row.source)}  target {sum(row.target)}/{len(row.target)}"
        )


if __name__ == "__main__":
    main()
