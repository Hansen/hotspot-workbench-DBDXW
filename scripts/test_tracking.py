# 作者：张怀森｜大冰的小屋
"""Regression tests for snapshot identity and evidence-based comparisons."""
import copy
import json
from pathlib import Path
import tempfile
import unittest
import tracking
import workbench as w


class TrackingTests(unittest.TestCase):
    def setUp(self):
        self.profile=w.default_profile('news')
        self.report={'schema_version':2,'date':'2026-12-05','updated_at':'2026-12-05T08:00:00+08:00','profile':self.profile,
          'sections':[dict(s,note='',items=[]) for s in self.profile['sections']], 'highlights':[],'sources':[],'notes':[]}
        self.item={'title':'Fixture','url':'https://example.com/1','source':'Fixture','summary':'fixture','reason':'fixture',
          'published_at':None,'published_note':'Unknown','checked_at':self.report['updated_at'],
          'verification':'single_source','verification_note':'fixture',
          'metrics':[{'label':'阅读量','value':'1万','source':'Fixture','url':'https://example.com/1','captured_at':self.report['updated_at']}]}
        self.report['sections'][0]['items']=[self.item]

    def difference(self,change):
        new=copy.deepcopy(self.report);change(new['sections'][0]['items'][0]['metrics'][0])
        return tracking.compare(tracking.entries(new),tracking.entries(self.report))[0]['metrics']

    def test_only_later_comparable_measurements(self):
        self.assertFalse(self.difference(lambda m:m.update(value='1.2万')))
        self.assertFalse(self.difference(lambda m:m.update(value='1.2万',captured_at='2026-12-04T08:00:00+08:00')))
        self.assertFalse(self.difference(lambda m:m.update(value='1.2万',captured_at='2026-12-06T08:00:00+08:00',url='https://other.example/1')))
        delta=self.difference(lambda m:m.update(value='1.2万',captured_at='2026-12-06T08:00:00+08:00'))[0]
        self.assertEqual(delta['delta'],'2000.0');self.assertTrue(delta['approximate'])

    def test_lower_bounds_not_subtracted(self):
        self.assertFalse(self.difference(lambda m:m.update(value='1.2万+',captured_at='2026-12-06T08:00:00+08:00')))

    def test_news_identity_survives_section_change(self):
        prior=tracking.entries(self.report)[0]['key']
        self.report['sections'][0]['id']='music'
        self.assertEqual(prior,tracking.entries(self.report)[0]['key'])
        self.item['url']='https://example.com/1?utm_source=test'
        self.assertEqual(prior,tracking.entries(self.report)[0]['key'])

    def test_absence_is_not_a_ranking_drop(self):
        change=tracking.compare([],tracking.entries(self.report))[0]
        self.assertEqual(change['state'],'not_selected');self.assertEqual(change['metrics'],[])

    def test_snapshot_idempotence_and_integrity(self):
        with tempfile.TemporaryDirectory() as folder:
            workspace=Path(folder)
            snapshots,writes,identity=tracking.snapshot_plan(workspace,{'2026-12-05':self.report},None,w.load_json,w.validate_report)
            w.commit(writes)
            again,writes,identity2=tracking.snapshot_plan(workspace,{'2026-12-05':self.report},None,w.load_json,w.validate_report)
            self.assertEqual(writes,[]);self.assertEqual(identity,identity2);self.assertEqual(len(again),1)
            file=next((workspace/'监控快照').glob('*/*.json'));changed=json.loads(file.read_text());changed['report']['notes']=['tampered'];file.write_text(json.dumps(changed))
            with self.assertRaises(ValueError):tracking.snapshot_plan(workspace,{},None,w.load_json,w.validate_report)

    def test_collection_preserves_failure_and_original_time(self):
        self.report['collection']={'attempted_at':'2026-12-06T08:00:00+08:00','sources':[{'label':'Fixture','url':'https://example.com','status':'failed','checked_at':'2026-12-06T08:00:00+08:00','data_at':'2026-12-05T08:00:00+08:00','note':'failed; retaining old observation'}]}
        w.validate_report(self.report)
        self.report['collection']['sources'][0]['data_at']='2026-12-07T08:00:00+08:00'
        with self.assertRaises(ValueError):w.validate_report(self.report)

if __name__=='__main__':unittest.main()
