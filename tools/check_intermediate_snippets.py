"""Check the supplied outputs of the authored Intermediate Python examples."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PAIR = re.compile(
    r"```python\n(.*?)\n```\n\n\*\*Expected output\*\*\n\n```text\n(.*?)\n```", re.S
)


def main():
    manifest = json.loads((ROOT / "docs/site.json").read_text())
    lessons = [
        page
        for page in manifest["pages"]
        if page.get("course") == "embodied-ai-intermediate" and page.get("lesson")
    ]
    checked = 0
    with tempfile.TemporaryDirectory(prefix="basics-examples-") as workdir:
        for lesson in lessons:
            source = ROOT / lesson["source"]
            text = source.read_text()
            pairs = PAIR.findall(text)
            if len(pairs) != 2 or text.count("```python\n") != 2:
                raise AssertionError(
                    str(source) + ": expected two paired Python/output examples"
                )
            for ordinal, (code, expected) in enumerate(pairs, 1):
                # Only trusted, repository-authored examples; never learner input.
                result = subprocess.run(
                    [sys.executable, "-I", "-B", "-c", code],
                    cwd=workdir,
                    capture_output=True,
                    text=True,
                    timeout=5,
                )
                if (
                    result.returncode
                    or result.stderr
                    or result.stdout != expected + "\n"
                ):
                    raise AssertionError(
                        "{} example {}: expected {!r}, got {!r}; stderr={!r}".format(
                            source.name,
                            ordinal,
                            expected + "\n",
                            result.stdout,
                            result.stderr,
                        )
                    )
                checked += 1
    print(
        "Verified {} Python examples across {} Intermediate lessons.".format(
            checked, len(lessons)
        )
    )


if __name__ == "__main__":
    main()
