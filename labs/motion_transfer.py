"""A standard-library exercise in planar motion transfer, not robot dynamics.

Run: python -B labs/motion_transfer.py [--output runs/motion-transfer.json]
The optional JSON retains all inputs, requested goals and tracking samples.
"""
import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path


def pair(values, name):
    if len(values) != 2 or not all(math.isfinite(v) for v in values):
        raise ValueError(name + " must contain two finite numbers")
    return tuple(float(v) for v in values)


@dataclass(frozen=True)
class Arm:
    lengths: tuple
    limits: tuple = ((-math.pi, math.pi), (-math.pi, math.pi))

    def __post_init__(self):
        lengths = pair(self.lengths, "lengths")
        object.__setattr__(self, "lengths", lengths)
        if min(lengths) <= 0 or len(self.limits) != 2:
            raise ValueError("Use two positive link lengths and two joint limits")
        object.__setattr__(self, "limits", tuple(pair(bounds, "joint bounds") for bounds in self.limits))
        for bounds in self.limits:
            lower, upper = pair(bounds, "joint bounds")
            if lower > upper:
                raise ValueError("Lower joint limit exceeds upper joint limit")

    def allows(self, angles):
        angles = pair(angles, "angles")
        return all(lo - 1e-12 <= q <= hi + 1e-12
                   for q, (lo, hi) in zip(angles, self.limits))


def forward(arm, angles):
    q1, q2 = pair(angles, "angles")
    l1, l2 = arm.lengths
    return (l1 * math.cos(q1) + l2 * math.cos(q1 + q2),
            l1 * math.sin(q1) + l2 * math.sin(q1 + q2))


def inverse(arm, point, reference=(0.0, 0.0)):
    x, y = pair(point, "point")
    reference = pair(reference, "reference")
    l1, l2 = arm.lengths
    cosine = (x * x + y * y - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if cosine < -1 - 1e-12 or cosine > 1 + 1e-12:
        raise ValueError("Goal is outside the arm's geometric workspace")
    bend = math.acos(max(-1.0, min(1.0, cosine)))
    candidates = []
    for q2 in (bend, -bend):
        q1 = math.atan2(y, x) - math.atan2(l2 * math.sin(q2), l1 + l2 * math.cos(q2))
        # Choose the equivalent angle nearest the reference inside each bound.
        # This also handles bounded joints whose convention lies outside [-pi, pi].
        angles = []
        for base, (lo, hi), ref in zip((q1, q2), arm.limits, reference):
            first = math.ceil((lo - base - 1e-12) / (2 * math.pi))
            last = math.floor((hi - base + 1e-12) / (2 * math.pi))
            if first > last:
                break
            turns = min(last, max(first, round((ref - base) / (2 * math.pi))))
            angles.append(base + turns * 2 * math.pi)
        if len(angles) == 2 and arm.allows(angles):
            candidates.append(tuple(angles))
    if not candidates:
        raise ValueError("Geometrically reachable goal has no admissible joint solution")
    return min(candidates, key=lambda q: sum((a - b) ** 2 for a, b in zip(q, reference)))


def distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def track(arm, desired, duration, dt=0.1, speeds=(0.5, 0.5), initial=(0.0, 0.0)):
    desired, angles, speeds = pair(desired, "desired"), pair(initial, "initial"), pair(speeds, "speeds")
    if not all(math.isfinite(v) and v > 0 for v in (duration, dt) + speeds):
        raise ValueError("Duration, interval and speeds must be finite and positive")
    steps = round(duration / dt)
    if steps < 1 or not math.isclose(steps * dt, duration, rel_tol=1e-9):
        raise ValueError("Duration must contain a whole number of intervals")
    if not arm.allows(desired) or not arm.allows(angles):
        raise ValueError("Initial and requested angles must respect joint limits")
    samples = [dict(time=0.0, angles=angles, endpoint=forward(arm, angles))]
    peak = 0.0
    for step in range(1, steps + 1):
        increments = tuple(max(-speed * dt, min(speed * dt, goal - q))
                           for goal, q, speed in zip(desired, angles, speeds))
        peak = max(peak, *(abs(change) / dt for change in increments))
        angles = tuple(q + change for q, change in zip(angles, increments))
        samples.append(dict(time=step * dt, angles=angles, endpoint=forward(arm, angles)))
    return dict(duration=duration, interval=dt, speed_limits=speeds,
                requested_angles=desired, peak_joint_speed=peak, samples=samples)


def experiment():
    source = Arm((0.6, 0.4))
    target = Arm((0.45, 0.35))
    short = Arm((0.3, 0.2))
    original_angles = (math.pi / 2, -math.pi / 2)
    goal = forward(source, original_angles)
    copied = forward(target, original_angles)
    adapted_angles = inverse(target, goal, reference=original_angles)
    adapted = forward(target, adapted_angles)
    scaled_goal = tuple(value * sum(short.lengths) / sum(source.lengths) for value in goal)
    scaled_angles = inverse(short, scaled_goal, reference=original_angles)
    scaled_endpoint = forward(short, scaled_angles)
    cases = [
        dict(id="copy_joint_angles", endpoint=copied, original_goal_error=distance(copied, goal)),
        dict(id="preserve_absolute_goal", angles=adapted_angles, endpoint=adapted,
             original_goal_error=distance(adapted, goal)),
    ]
    for name, arm in [("short_arm_absolute_goal", short),
                      ("restricted_joint_goal", Arm(target.lengths, ((-math.pi, math.pi), (-1.4, -1.1))))]:
        try:
            inverse(arm, goal, reference=original_angles)
        except ValueError as exc:
            cases.append(dict(id=name, lengths=arm.lengths, joint_limits=arm.limits,
                              requested_goal=goal, outcome="rejected", reason=str(exc)))
        else:
            raise AssertionError("Authored infeasible reference was unexpectedly accepted")
    cases.append(dict(id="short_arm_scaled_goal", goal_changed=True, requested_goal=scaled_goal,
                      endpoint=scaled_endpoint, requested_goal_error=distance(scaled_endpoint, scaled_goal),
                      original_goal_error=distance(scaled_endpoint, goal)))
    for name, duration in [("one_second_tracking", 1.0), ("four_second_tracking", 4.0)]:
        trajectory = track(target, adapted_angles, duration)
        cases.append(dict(id=name, original_goal_error=distance(trajectory["samples"][-1]["endpoint"], goal),
                          **trajectory))
    return dict(schema="course-motion-transfer-v1", units=dict(length="m", angle="rad", time="s"),
                scope="Authored planar kinematics; no learning, contact dynamics or physical-robot evaluation.",
                assumptions=["Shared calibrated planar base frame", "Point target only; no hand orientation",
                             "Authored joint speed limits and instantaneous rate response"],
                source_lengths=source.lengths, target_lengths=target.lengths, short_lengths=short.lengths,
                source_angles=original_angles, original_goal=goal, cases=cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = experiment()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x") as output:
            json.dump(report, output, indent=2, allow_nan=False)
            output.write("\n")
    print("Original goal: (%.3f, %.3f) m" % tuple(report["original_goal"]))
    for case in report["cases"]:
        if case.get("outcome") == "rejected":
            print(case["id"] + ": rejected")
        else:
            print("%s: original-goal error=%.6f m" % (case["id"], case["original_goal_error"]))


if __name__ == "__main__":
    main()
