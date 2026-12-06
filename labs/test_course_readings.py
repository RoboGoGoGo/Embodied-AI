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

    def test_basics_is_illustrated_reading_and_other_courses_keep_practice(self):
        import xml.etree.ElementTree as ET
        manifest = json.loads((ROOT / 'docs/site.json').read_text())
        course = next(c for c in manifest['courses'] if c['id'] == 'embodied-ai-basics')
        self.assertEqual(course['presentation'], 'illustrated')
        engine = (ROOT / 'labs/robot_workbench.mjs').read_text()
        lessons = [p for p in manifest['pages'] if p.get('lesson')]
        self.assertEqual(len(lessons), 30)
        for page in lessons:
            text = (ROOT / page['source']).read_text()
            for heading in ('What you will learn', 'The idea', 'Work it through', 'Check your understanding'):
                self.assertIn('## ' + heading, text)
            if page['course'] == 'embodied-ai-basics':
                self.assertNotIn('practice', page)
                self.assertNotIn('lab', page)
                self.assertIn('## Think it through', text)
                self.assertIn('## Explain it in your own words', text)
                self.assertNotRegex(text, r'```|## Browser experiment|robot-workbench/|Open the .*lab|Run the .*lab')
                images = re.findall(r'!\[([^]]+)\]\(([^)]+)\)', text)
                self.assertEqual(len(images), 1)
                alt, relative = images[0]
                self.assertGreater(len(alt), 50)
                asset = (ROOT / page['source']).parent / relative
                svg = ET.parse(asset).getroot()
                self.assertEqual(svg.attrib['width'], '1280')
                names = {node.tag.split('}')[-1] for node in svg.iter()}
                self.assertTrue({'title', 'desc'}.issubset(names))
                self.assertFalse({'script', 'foreignObject'}.intersection(names))
            else:
                self.assertRegex(engine, r'id:\s*[\'"]' + re.escape(page['practice']['mission']) + r'[\'"]')
                self.assertGreater(len(page['practice']['focus']), 50)
                self.assertIn('## Browser experiment', text)
            self.assertNotIn('A paper-reading submission must also', text)
