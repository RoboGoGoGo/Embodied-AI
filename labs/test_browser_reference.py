import json
import unittest
from pathlib import Path

from browser_reference import reference


class BrowserReferenceTests(unittest.TestCase):
    def test_committed_browser_reference_matches_executed_python_labs(self):
        saved = json.loads((Path(__file__).parents[1] / "docs/browser-reference.json").read_text())
        self.assertEqual(saved, reference())
        self.assertEqual(len(saved["cases"]), 34)


if __name__ == "__main__":
    unittest.main()
