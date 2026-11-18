"""Offline integrity checks for the captured research evidence, not claim truth tests."""
import hashlib,json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
class ResearchPackTests(unittest.TestCase):
 def test_all_saved_collection_counts(self):
  d=json.loads((ROOT/'videos/collection-sweep.json').read_text())
  self.assertEqual(len(d['collections']),6)
  for r in d['collections']:self.assertEqual(r['captured_entries'],r['displayed_count'],r['collection'])
 def test_every_candidate_has_exactly_one_caption_review(self):
  sources=json.loads((ROOT/'videos/video-source-ledger.json').read_text())+json.loads((ROOT/'videos/supplemental-source-ledger.json').read_text())
  self.assertEqual(len(sources),37);self.assertEqual(len({x['video_id'] for x in sources}),37)
  by_id={x['video_id']:x for x in sources};seen=[]
  for name in ['cohort-1','cohort-2','cohort-3','supplemental']:
   d=json.loads((ROOT/'videos'/(name+'-evidence.json')).read_text())
   for r in d.get('videos',d.get('records',[])):
    vid=r['video_id'];seen.append(vid);p=ROOT/'videos'/by_id[vid]['transcript_file']
    self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),r['caption_sha256'],vid)
    self.assertEqual(by_id[vid]['caption_status'],'retrieved')
    evidence=r.get('mechanisms',r.get('timestamp_notes',r.get('timestamp_evidence',[])))
    self.assertGreaterEqual(len(evidence),2,vid)
    text=p.read_text();caption_seconds=[int(x.split(':')[0])*60+int(x.split(':')[1]) for x in re.findall(r'^([0-9]+:[0-9]{2}) ',text,re.M)]
    for item in evidence:
     ts=item.get('at',item.get('timestamp'))
     self.assertRegex(ts,r'^\d+:\d\d$')
     minute,second=map(int,ts.split(':'));point=minute*60+second
     # Links may seek one second inside a caption, rather than at its event boundary.
     self.assertLessEqual(min(abs(point-t) for t in caption_seconds),1,(vid,ts))
     self.assertLessEqual(point,by_id[vid]['duration'])
  self.assertEqual(set(seen),set(by_id));self.assertEqual(len(seen),len(set(seen)))
 def test_archived_primary_source_hashes(self):
  rows=json.loads((ROOT/'sources/manifest.json').read_text());self.assertGreaterEqual(len(rows),40)
  for r in rows:self.assertEqual(hashlib.sha256((ROOT/r['archived_file']).read_bytes()).hexdigest(),r['sha256'],r['archived_file'])
 def test_paper_quote_anchors_exist_in_archived_sources(self):
  rows=json.loads((ROOT/'sources/manifest.json').read_text());paths={r['original_path']:ROOT/r['archived_file'] for r in rows}
  for line in (ROOT/'papers/claims-evidence.jsonl').read_text().splitlines():
   r=json.loads(line);self.assertIn(r['source_path'],paths)
   self.assertIn(r['quote'],paths[r['source_path']].read_text(),r['id'])
   self.assertLessEqual(len(r['quote'].split()),25)
if __name__=='__main__':unittest.main()
