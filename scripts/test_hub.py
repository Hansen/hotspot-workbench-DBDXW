# 作者：张怀森｜大冰的小屋
"""Integration checks for topic isolation and automatic entry refresh."""
import argparse
import copy
import json
from pathlib import Path
import tempfile
import unittest
import hub
import workbench as w


class HubTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.child = self.root / 'themes' / 'AI'
        for folder, topic in [(self.root, 'news'), (self.child, 'ai')]:
            folder.mkdir(parents=True, exist_ok=True)
            profile = w.default_profile('news'); profile['id'] = topic
            (folder / w.PROFILE_FILE).write_text(w.json_file(profile))
        self.report = {'schema_version':2,'date':'2026-12-06','updated_at':'2026-12-06T03:00:00+08:00',
                       'profile':w.load_json(self.root / w.PROFILE_FILE), 'sections':[], 'sources':[], 'notes':[]}
        self.report['sections'] = [dict(s, items=[], note='') for s in self.report['profile']['sections']]
        (self.root / w.ARCHIVE_DIR).mkdir()
        (self.root / w.ARCHIVE_DIR / '2026-12-06.json').write_text(w.json_file(self.report))

    def data(self):
        page = (self.root / w.OUTPUT_NAME).read_text()
        return json.loads(page.split('<script type="application/json" id="workbench-data">')[1].split('</script>')[0])

    def test_same_day_isolation_empty_topic_and_auto_refresh(self):
        original = (self.root / w.ARCHIVE_DIR / '2026-12-06.json').read_bytes()
        hub.register(self.root, self.root, '新闻')
        hub.register(self.root, self.child, 'AI 新闻')
        before = self.data()['workspaces']
        self.assertEqual([len(x['reports']) for x in before], [1, 0])
        self.assertNotEqual(before[0]['workspace_id'], before[1]['workspace_id'])
        incoming = copy.deepcopy(self.report)
        incoming['profile'] = w.load_json(self.child / w.PROFILE_FILE)
        incoming['brief'] = 'Child report </script> remains safe'
        file = self.root / 'incoming.json'; file.write_text(w.json_file(incoming))
        w.run(argparse.Namespace(command='publish',workspace=self.child,input=file,output_name=w.OUTPUT_NAME,template=None))
        after = self.data()['workspaces']
        self.assertEqual([len(x['reports']) for x in after], [1, 1])
        self.assertEqual(after[1]['reports'][0]['brief'], incoming['brief'])
        self.assertEqual([x['workspace_id'] for x in after], [x['workspace_id'] for x in before])
        self.assertEqual((self.root / w.ARCHIVE_DIR / '2026-12-06.json').read_bytes(), original)
        self.assertEqual(len(after[0]['history']), 1)
        self.assertEqual(len(after[1]['history']), 1)
        hub.build(self.root)
        self.assertEqual(len(self.data()['workspaces'][1]['history']), 1)
        w.run(argparse.Namespace(command='rebuild',workspace=self.root,output_name=w.OUTPUT_NAME,template=None))
        self.assertEqual(len(self.data()['workspaces']), 2)

    def test_rejected_registry_does_not_replace_entry(self):
        hub.register(self.root, self.root)
        original = (self.root / w.OUTPUT_NAME).read_bytes()
        manifest = w.load_json(self.root / hub.MANIFEST)
        manifest['topics'].append({'id':'other','label':'Other','workspace':'..'})
        with self.assertRaises(ValueError): hub.build(self.root, manifest)
        self.assertEqual((self.root / w.OUTPUT_NAME).read_bytes(), original)
        manifest['topics'][-1]['workspace'] = '.'
        with self.assertRaises(ValueError): hub.build(self.root, manifest)


if __name__ == '__main__':
    unittest.main()
