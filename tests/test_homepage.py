import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml
from bs4 import BeautifulSoup

import generate


class HomepageGenerationTests(unittest.TestCase):
    def test_generation_preserves_homepage_controls_and_shared_bio(self):
        data = yaml.safe_load(Path('cv.yaml').read_text())
        context = generate.MARKDOWN_CONTEXT
        with tempfile.TemporaryDirectory() as directory, \
                patch.dict(os.environ, WEBSITE_DIR=directory), \
                patch.object(context, 'BUILD_DIR', directory), \
                patch.object(context, '_output_file', str(Path(directory) / 'cv.md')), \
                patch.object(generate, 'add_repo_data', return_value='40k+'), \
                patch.object(generate, 'get_scholar_stats', return_value={'citations': '15k+', 'h_index': 47}), \
                contextlib.redirect_stdout(io.StringIO()):
            images = Path(directory) / 'images' / 'publications'
            images.mkdir(parents=True)
            (images / 'reflection2026beam.png').touch()
            generate.process_resume(context, data, preview=False)
            homepage = (Path(directory) / 'cv.md').read_text()
            bio = (Path(directory) / 'bio.md').read_text()

        html = BeautifulSoup(homepage, 'html.parser')
        self.assertEqual([section['id'] for section in html.select('.home-section')],
                         ['publications', 'code', 'presentations'])
        for name in ['publications', 'code', 'presentations']:
            self.assertEqual(html.select_one(f'#tab-{name}')['href'], f'#{name}')
            self.assertIsNotNone(html.select_one(f'#{name} > h2[id="-{name}"]'))
        self.assertIsNotNone(html.select_one('#about-intro'))
        self.assertIsNotNone(html.select_one('#bio[hidden]'))
        self.assertIsNotNone(html.select_one('#last-updated'))
        self.assertIn('{% include_relative bio.md %}', homepage)
        self.assertEqual(bio.split('---', 2)[2].strip(), data['about_formal'].strip())
        self.assertIn('{% include presentations.html %}', homepage)
        self.assertEqual(html.select_one('#tab-presentations').text, 'Presentations')
        self.assertIsNone(html.select_one('#presentations table'))
        self.assertNotIn('Penn ASSET Center Seminar', str(html.select_one('#presentations')))
        self.assertNotIn('<style>', homepage)
        self.assertNotIn('javascript:', homepage)
        self.assertTrue(html.select('.abstract-box'))
        for abstract in html.select('.abstract-box'):
            self.assertTrue(abstract.has_attr('data-nosnippet'))
            self.assertIsNotNone(html.select_one(f'button[aria-controls="{abstract["id"]}"][aria-expanded="false"]'))
        images = html.select('.publicationImg')
        self.assertEqual([image['src'] for image in images], ['images/publications/reflection2026beam.png'])
        self.assertTrue(images[0].get('alt'))


if __name__ == '__main__':
    unittest.main()
