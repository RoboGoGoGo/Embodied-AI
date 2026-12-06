"""Execute all graduate CPU baselines and retain reports for authored figures.

Run with the optional graduate CPU dependencies from the repository root.
This regenerates the selected source-data file; experiment CLI outputs remain new-only.
"""

from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "labs"))
import graduate


def main():
    output = ROOT / "assets/advanced/diagrams/lab-results.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    records = {}
    for week in range(1, 17):
        report, models, _ = graduate.run(week, seed=0)
        records[str(week)] = report
        print("Executed graduate week", week, flush=True)
    output.write_text(
        json.dumps(
            {
                "schemaVersion": 1,
                "source": "labs/graduate.py",
                "source_sha256": hashlib.sha256(
                    (ROOT / "labs/graduate.py").read_bytes()
                ).hexdigest(),
                "scope": "executed CPU teaching baselines; single seed except the three-seed capstone; not native robot results",
                "weeks": records,
            },
            indent=2,
            allow_nan=False,
        )
        + "\n"
    )


if __name__ == "__main__":
    main()
