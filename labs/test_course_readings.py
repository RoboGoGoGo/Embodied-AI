import datetime
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CoursePublicationTests(unittest.TestCase):
    def test_each_published_week_has_five_reviewed_recent_papers(self):
        manifest = json.loads((ROOT / 'docs/site.json').read_text())
        course = next(c for c in manifest['courses'] if c['id'] == 'embodied-ai-paper-reading')
        self.assertEqual(course['cadence'], 'weekly')
        self.assertEqual(course['papersPerWeek'], 5)
        self.assertNotIn('durationWeeks', course)
        review = json.loads((ROOT / 'docs/reading-source-review.json').read_text())
        urls = []
        for slug in course['lessons']:
            issue = next(p for p in manifest['pages'] if p['slug'] == slug)
            week = issue['readingWeek']
            self.assertEqual(datetime.date.fromisoformat(week['from']).weekday(), 0)
            self.assertEqual((datetime.date.fromisoformat(week['through']) -
                              datetime.date.fromisoformat(week['from'])).days, 6)
            self.assertLessEqual(week['from'], review['checkedAt'])
            window = issue.get('publicationWindow', week)
            text = (ROOT / issue['source']).read_text()
            self.assertEqual(len(issue['papers']), 5)
            for paper in issue['papers']:
                self.assertLessEqual(window['from'], paper['published'])
                self.assertLessEqual(paper['published'], window['through'])
                self.assertLessEqual(paper['published'], paper['verified'])
                self.assertLessEqual(paper['verified'], review['checkedAt'])
                self.assertRegex(paper['version'], r'^v[1-9]\d*$')
                month = paper['published'][2:7].replace('-', '')
                self.assertRegex(paper['url'], rf"^https://arxiv\.org/abs/{month}\.\d{{5}}{paper['version']}$")
                for field in ('title', 'url', 'published', 'summary'):
                    self.assertIn(paper[field], text)
                record = next(r for r in review['papers'] if r['url'] == paper['url'])
                self.assertEqual(record['version'], paper['version'])
                self.assertIn(record['fullTextUrl'], [
                    paper['url'].replace('/abs/', path) for path in ('/pdf/', '/html/')
                ])
                self.assertEqual(record['title'], paper['title'])
                self.assertEqual(record['published'], paper['published'])
                self.assertRegex(record['sha256'], r'^[a-f0-9]{64}$')
                self.assertGreater(record['characters'], 20000)
                urls.append(paper['url'])
            self.assertEqual(len(re.findall(r'^\d+\. \*\*\[', text, re.M)), 5)
            self.assertNotIn('## ', text)
            self.assertNotIn('| ---', text)
            self.assertNotIn('**Main finding.', text)
            self.assertNotIn('practice', issue)
        self.assertEqual(len(set(urls)), 5 * len(course['lessons']))
        self.assertEqual(len(review['papers']), len(urls))
        overview = next(p for p in manifest['pages'] if p['slug'] == course['overview'])
        self.assertEqual((ROOT / overview['source']).read_text().split('\n\n')[1], course['description'])
        self.assertEqual(len(overview['aliases']), 16)

    def test_basics_is_illustrated_reading_and_other_courses_keep_practice(self):
        import hashlib
        manifest = json.loads((ROOT / 'docs/site.json').read_text())
        course = next(c for c in manifest['courses'] if c['id'] == 'embodied-ai-basics')
        self.assertEqual(course['presentation'], 'illustrated')
        overview = next(page for page in manifest['pages'] if page['slug'] == course['overview'])
        self.assertEqual((ROOT / overview['source']).read_text().split('\n\n')[1], course['description'])
        self.assertEqual(overview['description'], course['description'])
        engine = (ROOT / 'labs/robot_workbench.mjs').read_text()
        provenance = json.loads((ROOT / 'assets/basics/images.json').read_text())
        self.assertEqual(len(provenance['images']), 10)
        lessons = [p for p in manifest['pages'] if p.get('lesson')]
        self.assertEqual(len(lessons), sum(len(c['lessons']) for c in manifest['courses']))
        for page in lessons:
            text = (ROOT / page['source']).read_text()
            if page.get('papers'):
                self.assertEqual(text.count('**['),5)
                self.assertNotIn('practice',page)
                continue
            for heading in ('What you will learn', 'The idea', 'Work it through', 'Check your understanding'):
                self.assertIn('## ' + heading, text)
            if page['course'] == 'embodied-ai-basics':
                self.assertNotIn('practice', page)
                self.assertNotIn('lab', page)
                self.assertIn('## Think it through', text)
                self.assertIn('## Explain it in your own words', text)
                self.assertIn('## Read the code', text)
                self.assertEqual(text.count('```python\n'), 2)
                self.assertEqual(text.count('**Expected output**'), 2)
                self.assertNotRegex(text, r'```(?:sh|bash)|## Browser experiment|robot-workbench/|Open the .*lab|Run the .*lab')
                images = re.findall(r'!\[([^]]+)\]\(([^)]+)\)', text)
                photos = [(alt, path) for alt, path in images if path.endswith('.webp')]
                diagrams = [(alt, path) for alt, path in images if path.endswith('.png')]
                self.assertEqual(len(photos), 1)
                self.assertEqual(len(diagrams), {2: 3, 3: 2}.get(page['lesson'], 1))
                self.assertEqual(len(images), len(photos) + len(diagrams))
                figures = json.loads((ROOT / 'assets/basics/diagrams/figures.json').read_text())['figures']
                import struct
                for alternative, relative_path in diagrams:
                    self.assertGreater(len(alternative), 50)
                    diagram = (ROOT / page['source']).parent / relative_path
                    record = next(f for f in figures if f['file'] == diagram.name)
                    self.assertEqual(record['lesson'], page['lesson'])
                    pixels = diagram.read_bytes()
                    self.assertEqual(pixels[:8], b'\x89PNG\r\n\x1a\n')
                    self.assertEqual(hashlib.sha256(pixels).hexdigest(), record['sha256'])
                    self.assertEqual(struct.unpack('>II', pixels[16:24]), (record['width'], record['height']))
                reflection = text.split('## Think it through\n', 1)[1].split('## Check your understanding', 1)[0]
                questions, answers = reflection.split('### Compare your reasoning\n', 1)
                self.assertEqual(len(re.findall(r'^\d+\. ', questions, re.M)),
                                 len(re.findall(r'^\d+\. ', answers, re.M)))
                self.assertEqual(text.count('**Trace one input.**'), 2)
                alt, relative = photos[0]
                self.assertGreater(len(alt), 50)
                asset = (ROOT / page['source']).parent / relative
                self.assertEqual(asset.suffix, '.webp')
                data = asset.read_bytes()
                self.assertEqual(data[:4], b'RIFF')
                self.assertEqual(data[8:12], b'WEBP')
                record = next(image for image in provenance['images'] if image['file'] == asset.name)
                self.assertEqual(hashlib.sha256(data).hexdigest(), record['sha256'])
                self.assertGreaterEqual(record['width'], 1024)
                self.assertGreaterEqual(record['height'], 600)
                self.assertIn('AI-generated illustration', text)
            else:
                self.assertRegex(engine, r'id:\s*[\'"]' + re.escape(page['practice']['mission']) + r'[\'"]')
                self.assertGreater(len(page['practice']['focus']), 50)
                self.assertIn('## Browser experiment', text)
            self.assertNotIn('A paper-reading submission must also', text)


class SemesterPublicationTests(unittest.TestCase):
    def test_sixteen_week_order_equations_code_figures_and_legacy_links(self):
        import hashlib
        manifest=json.loads((ROOT/'docs/site.json').read_text())
        course=next(c for c in manifest['courses'] if c['id']=='embodied-ai-intermediate')
        self.assertEqual(course['durationWeeks'],16)
        pages=[next(p for p in manifest['pages'] if p['slug']==slug) for slug in course['lessons']]
        self.assertEqual([p['lesson'] for p in pages],list(range(1,17)))
        aliases={alias for p in pages for alias in p.get('aliases',[])}
        self.assertEqual(aliases,{'01-episode-contracts','02-imitation-baselines','03-reward-and-exploration','04-system-identification','05-programmatic-experience','06-reproducible-comparisons'})
        overview=next(p for p in manifest['pages'] if p['slug']==course['overview'])
        self.assertEqual((ROOT/overview['source']).read_text().split('\n\n')[1],course['description'])
        inventory=json.loads((ROOT/'assets/intermediate/diagrams/figures.json').read_text())
        self.assertEqual(len(inventory['figures']),32)
        data=ROOT/'assets/intermediate/diagrams/lab-results.json'
        self.assertEqual(hashlib.sha256(data.read_bytes()).hexdigest(),inventory['data_sha256'])
        report=json.loads(data.read_text())
        self.assertEqual(report['source_sha256'],hashlib.sha256((ROOT/'labs/semester.py').read_bytes()).hexdigest())
        for page in pages:
            text=(ROOT/page['source']).read_text()
            self.assertIn('$$',text)
            self.assertEqual(text.count('```python\n'),2)
            self.assertEqual(text.count('**Trace one input.**'),2)
            self.assertIn('### Compare your reasoning',text)
            self.assertIn('--week '+str(page['lesson']),text)
            images=re.findall(r'!\[([^]]+)\]\(([^)]+)\)',text)
            self.assertEqual(len(images),2)
            for alt,relative in images:
                self.assertGreater(len(alt),50)
                file=(ROOT/page['source']).parent/relative
                record=next(f for f in inventory['figures'] if f['file']==file.name)
                self.assertEqual(record['week'],page['lesson'])
                self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(),record['sha256'])

class GraduatePublicationTests(unittest.TestCase):
    def test_graduate_sequence_figures_provenance_and_six_old_readers(self):
        import hashlib
        import struct
        manifest=json.loads((ROOT/'docs/site.json').read_text())
        course=next(c for c in manifest['courses'] if c['id']=='embodied-ai-advanced')
        self.assertEqual(course['durationWeeks'],16)
        self.assertEqual(course['level'],'Advanced')
        pages=[next(p for p in manifest['pages'] if p['slug']==slug) for slug in course['lessons']]
        self.assertEqual([p['lesson'] for p in pages],list(range(1,17)))
        self.assertEqual({a for p in pages for a in p.get('aliases',[])},{'01-partial-observability','02-sequence-policies','03-world-model-shift','04-transfer-and-retention','05-learning-to-improve','06-research-capstone'})
        overview=next(p for p in manifest['pages'] if p['slug']==course['overview'])
        self.assertEqual((ROOT/overview['source']).read_text().split('\n\n')[1],course['description'])
        self.assertEqual(overview['description'],course['description'])
        inventory=json.loads((ROOT/'assets/advanced/diagrams/figures.json').read_text())
        data=ROOT/'assets/advanced/diagrams/lab-results.json'
        self.assertEqual(hashlib.sha256(data.read_bytes()).hexdigest(),inventory['data_sha256'])
        report=json.loads(data.read_text())
        source_hash=hashlib.sha256((ROOT/'labs/graduate.py').read_bytes()).hexdigest()
        self.assertEqual(report['source_sha256'],source_hash)
        self.assertEqual(len(inventory['figures']),32)
        for page in pages:
            text=(ROOT/page['source']).read_text()
            self.assertGreater(len(text.split()),1100)
            self.assertIn('$$',text)
            self.assertEqual(text.count('```python\n'),2)
            self.assertEqual(text.count('**Trace one input.**'),2)
            self.assertIn('### Compare your reasoning',text)
            self.assertIn('--week '+str(page['lesson'])+' ',text)
            self.assertIn('## Primary reading',text)
            self.assertIn('## Reference observation',text)
            entry=report['weeks'][str(page['lesson'])]
            self.assertEqual(entry['source_sha256'],source_hash)
            self.assertRegex(entry['candidate_sha256'],r'^[a-f0-9]{64}$')
            images=re.findall(r'!\[([^]]+)\]\(([^)]+)\)',text)
            self.assertEqual(len(images),2)
            for alt,relative in images:
                self.assertGreater(len(alt),50)
                file=(ROOT/page['source']).parent/relative
                record=next(f for f in inventory['figures'] if f['file']==file.name)
                pixels=file.read_bytes()
                self.assertEqual(record['week'],page['lesson'])
                self.assertEqual(pixels[:8],b'\x89PNG\r\n\x1a\n')
                self.assertEqual(hashlib.sha256(pixels).hexdigest(),record['sha256'])
                self.assertEqual(struct.unpack('>II',pixels[16:24]),(record['width'],record['height']))
        study=report['weeks']['16']['result']['study']
        self.assertEqual([r['seed'] for r in study],[0,1,2])
        self.assertEqual(len({r['candidate_sha256'] for r in study}),3)
