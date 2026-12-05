import pathlib
import runpy
import tempfile
import unittest
import xml.etree.ElementTree as ET


class FakeTLSSiteTest(unittest.TestCase):
    def test_generated_page_and_assets(self):
        script = pathlib.Path(__file__).resolve().parents[1] / 'roles/proxy/files/generate-decoy.py'
        generate = runpy.run_path(str(script))['generate']
        with tempfile.TemporaryDirectory() as tmp:
            site = pathlib.Path(tmp)
            generate(site)
            self.assertIn('src="/art.svg"', (site / 'index.html').read_text())
            self.assertEqual(ET.parse(site / 'art.svg').getroot().tag, '{http://www.w3.org/2000/svg}svg')
            self.assertIn('Disallow: /', (site / 'robots.txt').read_text())
