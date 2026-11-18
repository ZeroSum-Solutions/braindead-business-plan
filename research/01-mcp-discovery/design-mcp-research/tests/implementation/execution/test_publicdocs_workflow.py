import unittest,subprocess,json
from publicdocs_benchmark import NODE,WORKFLOW
class PublicDocsWorkflow(unittest.TestCase):
 def test_docs_dedupe_and_details(self):
  fake="""
  const wrap=x=>({content:[{type:'text',text:typeof x==='string'?x:JSON.stringify(x)}]});
  let calls=0;const call=async(s,n,a)=>{calls++;
  if(s==='library')return wrap({results:[{ref:'a'},{ref:'a'}]});
  if(s==='memory')return wrap({result:'{"results":[{"id":"m"}]}'});
  if(n==='search_openai_docs')return wrap({hits:[{url:'https://developers.openai.com/a#x'},{url:'https://developers.openai.com/a#y'},{url:'https://developers.openai.com/b'}]});
  if(n==='search_docs_by_lang_chain')return wrap('Page: oss/python/a\\nPage: oss/python/b');
  if(n==='search_docs')return wrap('**URL:** https://platform.claude.com/docs/a\\n**URL:** https://platform.claude.com/docs/b');
  return wrap(JSON.stringify(a)+' Keyboard Accessibility');};
  const value=await research(call,'medium');console.log(JSON.stringify({value,calls}));
  """
  r=subprocess.run([NODE,'--input-type=module'],input=WORKFLOW+fake,capture_output=True,text=True,timeout=5)
  self.assertEqual(r.returncode,0,r.stderr);x=json.loads(r.stdout)
  self.assertEqual(x['calls'],11);self.assertEqual(x['value']['openai']['unique_count'],2)
  self.assertEqual(x['value']['openai']['selected'][0]['detail'],{'id_present':True,'has_keyboard':True,'has_accessibility':True})
