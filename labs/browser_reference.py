"""Export deterministic chapter results for browser implementation parity checks.

This executes the Python labs. It does not run or grade the browser policies.
"""

import argparse
import hashlib
import json
from pathlib import Path

import imitation
import planning
import rover


def reference():
    cases = []
    for gain, delay, bias in ((20, 0, 0), (14, 0, 0), (20, 1, 0), (14, 0, 4)):
        for preset, policy in (
            ("starter", rover.fixed_sequence),
            ("reference", rover.compensate_for_delay),
        ):
            trial = rover.run(policy, gain=gain, delay=delay, bias=bias)
            cases.append(
                dict(
                    name="feedback %s gain=%s delay=%s bias=%s"
                    % (preset, gain, delay, bias),
                    lab="feedback",
                    preset=preset,
                    options=dict(gain=gain, delay=delay, bias=bias),
                    success=trial.success,
                    steps=trial.commands,
                    final_gap=trial.final_gap,
                )
            )
    for recovery, examples in ((False, imitation.NOMINAL), (True, imitation.RECOVERY)):
        for offset in (-2, -1, 0, 1, 2):
            for budget in (2, 3):
                trial = imitation.run(imitation.fit(examples), offset, budget)
                cases.append(
                    dict(
                        name="recovery=%s offset=%s budget=%s"
                        % (recovery, offset, budget),
                        lab="recovery",
                        preset="starter",
                        options=dict(recovery=recovery, offset=offset, budget=budget),
                        success=trial.success,
                        steps=len(trial.actions),
                        final_offset=trial.final_offset,
                    )
                )
    for gain in (10, 12, 16):
        trials = planning.compare(actual_gain=gain)
        for preset, key in (
            ("starter", "Fixed plan"),
            ("reference", "Replan, updated model"),
        ):
            trial = trials[key]
            cases.append(
                dict(
                    name="planning %s gain=%s" % (preset, gain),
                    lab="planning",
                    preset=preset,
                    options=dict(gain=gain),
                    success=abs(trial.remaining) <= 2,
                    steps=len(trial.commands),
                    final_gap=trial.remaining,
                )
            )
    sources = {
        name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
        for name in ("rover.py", "imitation.py", "planning.py")
    }
    return dict(
        schema="embodied-ai-browser-reference-v1",
        source_repository="https://github.com/RoboGoGoGo/Embodied-AI",
        source_sha256=sources,
        cases=cases,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    text = json.dumps(reference(), indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
