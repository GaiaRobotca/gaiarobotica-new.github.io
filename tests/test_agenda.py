import json
import sys
import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from render_agenda import render

class CalendarTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'data/agenda.json').read_text())

    def test_public_source_and_unique_dates(self):
        self.assertEqual(len(self.data['events']), 44)
        self.assertEqual(len({event['id'] for event in self.data['events']}), 44)
        html = render(self.data)
        self.assertEqual(html.count('class="agenda-event"'), 44)
        self.assertIn('data-start="2027-02-13" data-end="2027-02-15"', html)
        self.assertIn(html, (ROOT / 'paginas/agenda.html').read_text())
        for event in self.data['events']:
            self.assertEqual(set(event), {'id','date','endDate','title','semester','audience','time','deadline'})

    def test_duplicate_or_reverse_range_rejected(self):
        self.data['events'].append(self.data['events'][0])
        with self.assertRaises(ValueError):
            render(self.data)
        self.data['events'].pop()
        self.data['events'][0]['endDate'] = '2027-01-01'
        with self.assertRaises(ValueError):
            render(self.data)

    def test_html_escaped(self):
        self.data['events'][0]['title'] = '<script>alert(1)</script>'
        self.assertNotIn('<script>', render(self.data))
        self.assertIn('&lt;script&gt;', render(self.data))

    def test_maria_preserved(self):
        team=json.loads((ROOT/'data/team.json').read_text())['members']
        maria=[m for m in team if m['name']=='Maria Cecília']
        self.assertEqual(len(maria),1)
        self.assertEqual(maria[0]['status'],'former')
        self.assertTrue((ROOT/maria[0]['photo']).exists())
        self.assertNotIn('Maria Cecília',(ROOT/'index.html').read_text())
        self.assertIn('Maria Cecília',(ROOT/'paginas/ex-membros.html').read_text())

if __name__ == '__main__':
    unittest.main()
