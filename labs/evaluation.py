"""Chapter 8 lab: recover the experiment hidden by an aggregate success rate.

These are authored example records, not robot measurements. Reset errors count
as unsuccessful scheduled attempts in this explicitly chosen protocol.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Attempt:
    method: str
    training_run: int
    condition: str
    scene: int
    outcome: str
    dropped: Optional[bool] = False

    @property
    def key(self):
        return self.training_run, self.condition, self.scene

    @property
    def success(self):
        return self.outcome == "pass"


def validate(records):
    seen = set()
    for row in records:
        identity = (row.method, row.key)
        if identity in seen:
            raise ValueError("duplicate scheduled attempt")
        seen.add(identity)
        if row.outcome not in ("pass", "miss", "reset error"):
            raise ValueError("unknown outcome")
        if row.dropped is not None and type(row.dropped) is not bool:
            raise ValueError("drop evidence must be true, false or unknown")


def score(records):
    records = tuple(records)
    validate(records)
    if not records:
        raise ValueError("no scheduled attempts")
    counts = Counter(row.outcome for row in records)
    return dict(
        attempts=len(records),
        successes=counts["pass"],
        reset_errors=counts["reset error"],
        success_rate=counts["pass"] / len(records),
        completed_without_known_drop=sum(
            row.success and row.dropped is False for row in records
        ),
        unknown_drop_evidence=sum(row.dropped is None for row in records),
    )


def paired_difference(first, second):
    """Compare exactly the same training-run/condition/scene schedule."""
    first, second = tuple(first), tuple(second)
    validate(first)
    validate(second)
    if (
        len({row.method for row in first}) != 1
        or len({row.method for row in second}) != 1
    ):
        raise ValueError("supply one method per side")
    a, b = {row.key: row for row in first}, {row.key: row for row in second}
    if not a or a.keys() != b.keys():
        raise ValueError("paired methods must retain the same scheduled attempts")
    return dict(
        improved=sum(not a[key].success and b[key].success for key in a),
        regressed=sum(a[key].success and not b[key].success for key in a),
        unchanged=sum(a[key].success == b[key].success for key in a),
        attempts=len(a),
    )


def headline_example():
    return tuple(
        Attempt(
            "Example controller",
            0,
            condition,
            scene,
            "pass" if scene < passes else "miss",
        )
        for condition, total, passes in (
            ("Familiar floor", 10, 10),
            ("New floor", 5, 4),
            ("Changed sensor", 5, 2),
        )
        for scene in range(total)
    )


def training_example():
    return tuple(
        Attempt(
            "Example learner",
            run,
            "Held-out scene",
            scene,
            "pass" if scene < passes else "miss",
        )
        for run, passes in enumerate((9, 6, 3))
        for scene in range(10)
    )


def main():
    records = headline_example()
    for label, selected in (
        ("Pooled", records),
        (
            "Held out",
            tuple(row for row in records if row.condition != "Familiar floor"),
        ),
    ):
        result = score(selected)
        print(
            f"{label:16} {result['successes']}/{result['attempts']} = {result['success_rate']:.0%}"
        )
    groups = defaultdict(list)
    for row in records:
        groups[row.condition].append(row)
    for condition, selected in groups.items():
        result = score(selected)
        print(f"  {condition:16} {result['successes']}/{result['attempts']}")
    repeated = training_example()
    print(
        "Independent training runs: "
        + ", ".join(
            f"{score(row for row in repeated if row.training_run == run)['successes']}/10"
            for run in range(3)
        )
    )
    print("The 30 rollouts are tests of 3 trained policies, not 30 retrainings.")
    original = tuple(
        Attempt("Before", 0, "Same scene", i, outcome)
        for i, outcome in enumerate(("pass", "pass", "miss", "miss"))
    )
    changed = tuple(
        Attempt("After", 0, "Same scene", i, outcome)
        for i, outcome in enumerate(("pass", "miss", "pass", "pass"))
    )
    print("Paired before/after:", paired_difference(original, changed))
    errors = (
        Attempt("Example", 0, "Same scene", 0, "pass"),
        Attempt("Example", 0, "Same scene", 1, "reset error", None),
    )
    print("One pass, one reset error:", score(errors))


if __name__ == "__main__":
    main()
