# 作者：张怀森｜大冰的小屋
"""Verify preview isolation and the actual distributable boundary."""
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
import demo
import package
import check_release


class ReleaseTests(unittest.TestCase):
    def test_bilingual_release_contract(self):
        self.assertEqual(check_release.check(), [])

    def test_demo_is_explicitly_fictional_in_all_topics(self):
        page=demo.preview()
        self.assertNotIn('__WORKBENCH_I18N__',page)
        self.assertIn("const STORAGE_KEY='hotspot-ui-language'",page)
        data=json.loads(page.split('<script type="application/json" id="workbench-data">')[1].split('</script>')[0])
        self.assertEqual(len(data['workspaces']),2)
        for topic in data['workspaces']:
            self.assertTrue(topic['preview'])
            self.assertEqual(topic['history'],[])
            for report in topic['reports']:
                self.assertIn('DEMO',report['brief'])
                for item in report['_entries']:
                    self.assertTrue(item['url'].startswith('https://example.com/'))

    def test_package_has_single_root_and_no_workspaces(self):
        with tempfile.TemporaryDirectory() as folder:
            target=Path(folder)/'skill.zip';count,digest=package.build(target)
            with zipfile.ZipFile(target) as archive:
                self.assertEqual(len(archive.namelist()),count)
                self.assertTrue(all(n.startswith('music-hotspot-workbench/') for n in archive.namelist()))
                self.assertFalse(any('/日报归档/' in n or '/缓存/' in n or '/.git/' in n or '__pycache__' in n for n in archive.namelist()))
                self.assertIn('music-hotspot-workbench/LICENSE',archive.namelist())
                self.assertIn('music-hotspot-workbench/assets/i18n.js',archive.namelist())
            self.assertEqual(len(digest),64)
            with self.assertRaises(ValueError):package.build(target)


if __name__=='__main__':unittest.main()
