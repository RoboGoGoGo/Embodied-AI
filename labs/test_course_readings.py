import datetime
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CoursePublicationTests(unittest.TestCase):
    def test_required_readings_are_dated_recent_versioned_primary_sources(self):
        manifest = json.loads((ROOT / 'docs/site.json').read_text())
        course = next(c for c in manifest['courses'] if c['id'] == 'embodied-ai-paper-reading')
        window = course['readingWindow']
        start, end = (datetime.date.fromisoformat(window[k]) for k in ('from', 'through'))
        readings = [p for p in manifest['pages'] if p.get('paper')]
        self.assertEqual(len(readings), 8)
        aliases = []
        for page in readings:
            paper = page['paper']
            date = datetime.date.fromisoformat(paper['published'])
            self.assertLessEqual(start, date)
            self.assertLessEqual(date, end)
            self.assertRegex(paper['url'], r'^https://arxiv.org/abs/26(?:11|12)\.\d{5}v1$')
            text = (ROOT / page['source']).read_text()
            for field in ('title', 'url', 'published'):
                self.assertIn(paper[field], text)
            self.assertIn('## Primary reading', text)
            self.assertIn('## Browser experiment', text)
            aliases.extend(page['aliases'])
        self.assertEqual(len(aliases), len(set(aliases)))

    def test_every_lesson_has_specific_executable_practice_and_learning_sections(self):
        manifest = json.loads((ROOT / 'docs/site.json').read_text())
        engine = (ROOT / 'labs/robot_workbench.mjs').read_text()
        lessons = [p for p in manifest['pages'] if p.get('lesson')]
        self.assertEqual(len(lessons), 30)
        for page in lessons:
            text = (ROOT / page['source']).read_text()
            self.assertRegex(engine, r'id:\s*[\'"]' + re.escape(page['practice']['mission']) + r'[\'"]')
            self.assertGreater(len(page['practice']['focus']), 50)
            for heading in ('What you will learn', 'The idea', 'Work it through', 'Your task', 'Browser experiment', 'Check your understanding', 'What to submit'):
                self.assertIn('## ' + heading, text)
            self.assertNotIn('A paper-reading submission must also', text)
