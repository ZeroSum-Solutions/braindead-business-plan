"""Exercise real reducers with duplicates, detail verification and source failure."""
import json,subprocess,unittest
from pathlib import Path
from expanded_benchmark import NODE,WORKFLOW

FIXTURE='''
const wrap=x=>({content:[{type:'text',text:typeof x==='string'?x:JSON.stringify(x)}]});
let count=0;
const call=async(s,n,a)=>{count++;
 if(s==='library')return wrap({results:[{ref:'b'},{ref:'a'},{ref:'a'}]});
 if(s==='memory')return wrap({result:JSON.stringify({results:[{id:'m'}]})});
 if(n==='refero_search_screens')return wrap({records:[{uuid:'b',site:{name:'B'},refero_url:'burl'},{uuid:'a',site:{name:'A'},refero_url:'aurl'}]});
 if(n==='60fps_search_shots')return {structuredContent:{results:[{slug:'z',title:'Z',shotUrl:'zurl'},{slug:'y',title:'Y',shotUrl:'yurl'}]}};
 if(n==='search_docs')return wrap('**URL:** https://platform.claude.com/docs/b\\n**URL:** https://platform.claude.com/docs/a');
 return wrap(JSON.stringify(a)+' Keyboard ACCESSIBILITY');
};
'''
class WorkflowTests(unittest.TestCase):
 def run_js(self,tail):
  r=subprocess.run([NODE,'--input-type=module'],input=WORKFLOW+FIXTURE+tail,capture_output=True,text=True,timeout=5)
  self.assertEqual(r.returncode,0,r.stderr)
  return json.loads(r.stdout)
 def test_dedup_select_detail_and_exact_call_budget(self):
  for level,expected in [('small',5),('medium',11),('large',19)]:
   # Fixture has two records/source, so large makes only 6 detail reads, not 9.
   r=self.run_js(f"console.log(JSON.stringify({{value:await research(call,'{level}'),count}}));")
   self.assertEqual(r['count'],expected)
   self.assertEqual(r['value']['library'],{'unique_count':2,'selected':[{'id':'a'},{'id':'b'}]})
   self.assertEqual(r['value']['refero']['selected'][0]['id'],'a')
   if level!='small':self.assertEqual(r['value']['motion']['selected'][0]['detail'],{'id_present':True,'has_keyboard':True,'has_accessibility':True})
 def test_source_error_fails_instead_of_fabricating_result(self):
  r=self.run_js("try{await research(async()=>({isError:true}),'small');console.log('false')}catch{console.log('true')}")
  self.assertTrue(r)
