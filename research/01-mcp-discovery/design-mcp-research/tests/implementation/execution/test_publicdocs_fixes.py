"""Offline regressions for the expanded-escalation fix batch. No live sources, credentials or models."""
import json,subprocess,tempfile,threading,unittest,urllib.request
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import publicdocs_benchmark as pb
import publicdocs_models as pm
import readonly_relay as rr

FAKE='''
const wrap=x=>({content:[{type:'text',text:typeof x==='string'?x:JSON.stringify(x)}]});
const seen=[];const call=async(s,n,a)=>{seen.push([s,n,a]);
 if(s==='library')return wrap({results:[{ref:'b'},{ref:'a'}]});
 if(s==='memory')return wrap({result:'{"results":[{"id":"m"}]}'});
 if(n==='search_openai_docs')return wrap({hits:[{url:'https://developers.openai.com/only#x'}]});
 if(n==='search_docs_by_lang_chain')return wrap(LANG);
 if(n==='search_docs')return wrap('**URL:** https://platform.claude.com/docs/a\\n**URL:** https://platform.claude.com/docs/b\\n**URL:** https://platform.claude.com/docs/c');
 return wrap(JSON.stringify(a)+' keyboard');};
'''
def js(tail,lang='Page: oss/a\\nPage: oss/b'):
 r=subprocess.run([pb.NODE,'--input-type=module'],input=pb.WORKFLOW+FAKE.replace('LANG',json.dumps(lang).replace('\\\\','\\'))+tail,capture_output=True,text=True,timeout=10)
 return r

class WorkflowPlan(unittest.TestCase):
 def test_budget_derives_from_selected_rows(self):
  for level,expected in [('small',5),('medium',5+1+2+2),('large',13+1+2+3)]:
   r=js(f"const v=await research(call,'{level}');console.log(JSON.stringify({{plan:plannedCalls('{level}',v),seen}}));")
   self.assertEqual(r.returncode,0,r.stderr);x=json.loads(r.stdout)
   self.assertEqual(len(x['seen']),expected)
   key=lambda c:json.dumps(c,sort_keys=True)
   self.assertEqual(sorted(map(key,x['plan'])),sorted(map(key,x['seen'])))
 def test_unrecognized_or_empty_docs_text_fails(self):
  for lang in ['','Nothing recognizable here']:
   r=js("try{await research(call,'small');console.log('accepted')}catch(e){console.log(e.name+': '+e.message)}",lang)
   self.assertIn('WorkflowShapeError',r.stdout)
 def test_empty_selection_fails(self):
  r=subprocess.run([pb.NODE,'--input-type=module'],input=pb.WORKFLOW+FAKE.replace('LANG',"'Page: oss/a'").replace("{results:[{ref:'b'},{ref:'a'}]}","{results:[]}")+"try{await research(call,'small');console.log('accepted')}catch(e){console.log(e.name+': '+e.message)}",capture_output=True,text=True,timeout=10)
  self.assertIn('Empty selection: library',r.stdout)
 def test_relay_public_queries_match_workflow(self):
  r=subprocess.run([pb.NODE,'--input-type=module'],input=pb.WORKFLOW+"console.log(JSON.stringify(searchTasks('large')))",capture_output=True,text=True,timeout=10)
  public={}
  for s,n,a in json.loads(r.stdout):
   if n in rr.PUBLIC_QUERIES:public.setdefault(n,[]).append(a)
  key=lambda a:json.dumps(a,sort_keys=True)
  self.assertEqual({n:sorted(map(key,v)) for n,v in public.items()},{n:sorted(map(key,v)) for n,v in rr.PUBLIC_QUERIES.items()})

class PublicQueryEnforcement(unittest.TestCase):
 def test_only_exact_public_queries(self):
  self.assertTrue(rr.valid_arguments('search_openai_docs',{'query':'MCP','limit':5}))
  self.assertTrue(rr.valid_arguments('search_docs_by_lang_chain',{'query':'tool calling'}))
  self.assertFalse(rr.valid_arguments('search_openai_docs',{'query':'DESIGN-TASTE private note','limit':5}))
  self.assertFalse(rr.valid_arguments('search_docs',{'query':'MCP','limit':5.0}))
  self.assertFalse(rr.valid_arguments('search_docs',{'query':'MCP','limit':True}))
  self.assertFalse(rr.valid_arguments('search_docs',{'query':'MCP'}))

class Upstream(BaseHTTPRequestHandler):
 mode='ok'
 def do_POST(self):
  body=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
  self.server.seen.append((self.path,body,self.headers.get('Authorization')))
  if 'id' not in body:self.send_response(202);self.send_header('Content-Length','0');self.end_headers();return
  m=body['method']
  if m=='initialize':result={'protocolVersion':'2025-03-26','capabilities':{}}
  elif m=='tools/list':result={'tools':[{'name':'search_docs'}],**({'nextCursor':'p2'} if self.server.mode=='paged' else {})}
  elif self.server.mode=='tool_error':result={'isError':True,'content':[{'type':'text','text':'SECRET-BODY'}]}
  elif self.server.mode=='rpc_error':
   return self.sse({'jsonrpc':'2.0','id':body['id'],'error':{'code':-32000,'message':'SECRET-BODY'}})
  else:result={'content':[{'type':'text','text':'ok'}]}
  self.sse({'jsonrpc':'2.0','id':body['id'],'result':result})
 def sse(self,msg):
  # Multi-line SSE data plus an unrelated notification event before the response.
  data=('event: message\ndata: {"jsonrpc":"2.0","method":"notifications/progress"}\n\n'+'event: message\n'+''.join('data: '+l+'\n' for l in json.dumps(msg,indent=1).splitlines())+'\n').encode()
  self.send_response(200);self.send_header('Content-Type','text/event-stream');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def log_message(self,*a):pass

def serve(handler):
 s=ThreadingHTTPServer(('127.0.0.1',0),handler);s.seen=[];s.mode='ok'
 threading.Thread(target=s.serve_forever,daemon=True).start();return s

class RelayAuditAndRoutes(unittest.TestCase):
 def setUp(self):
  self.up=serve(Upstream);self.audit=Path(tempfile.mkdtemp())/'audit.jsonl'
  t=f'http://127.0.0.1:{self.up.server_port}'
  self.relay=serve(rr.make_handler({'/design/mcp':(t+'/design','search_library'),'/docs/mcp':(t+'/docs',{'search_docs','get_doc'}),
                                     '/down/mcp':('http://127.0.0.1:9/mcp',{'search_docs'})},self.audit))
 def tearDown(self):
  for s in (self.relay,self.up):s.shutdown();s.server_close()
 def rpc(self,route,method,params,headers=None):
  req=urllib.request.Request(f'http://127.0.0.1:{self.relay.server_port}{route}',json.dumps({'jsonrpc':'2.0','id':7,'method':method,'params':params}).encode(),{'Content-Type':'application/json',**(headers or {})})
  try:
   with urllib.request.urlopen(req,timeout=10) as r:return r.status,json.loads(r.read() or b'null')
  except urllib.error.HTTPError as e:return e.code,None
 def records(self):return [json.loads(l) for l in self.audit.read_text().splitlines()]
 def test_every_outcome_audited_without_raw_arguments(self):
  good={'query':'MCP','limit':5}
  self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':good})
  self.rpc('/docs/mcp','tools/call',{'name':'delete_doc','arguments':{'path':'x'}})
  self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':{'query':'private memory text','limit':5}})
  self.rpc('/docs/mcp','resources/write',{})
  self.rpc('/down/mcp','tools/call',{'name':'search_docs','arguments':good})
  self.rpc('/nowhere/mcp','ping',{})
  self.up.mode='tool_error';self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':good})
  self.up.mode='rpc_error';self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':good})
  rec=self.records()
  self.assertEqual([r['outcome'] for r in rec],['success','tool_denied','arguments_denied','method_denied','transport_error','unknown_route','tool_error','rpc_error'])
  self.assertEqual(rec[0]['args_sha256'],rr.args_sha256(good))
  self.assertEqual(rec[-1]['rpc_code'],-32000)
  text=self.audit.read_text()
  for secret in ['private memory text','SECRET-BODY','"query"']:self.assertNotIn(secret,text)
  self.assertEqual(len([s for s in self.up.seen if s[1].get('method')=='tools/call']),3)
 def test_multi_route_private_query_and_bearer_boundary(self):
  status,body=self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':{'query':'design preferences','limit':5}},{'Authorization':'Bearer synthetic'})
  self.assertIn('error',body);self.assertEqual(self.up.seen,[])
  status,body=self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':{'query':'MCP','limit':5}},{'Authorization':'Bearer synthetic'})
  self.assertIn('result',body);self.assertIsNone(self.up.seen[-1][2]);self.assertEqual(self.up.seen[-1][0],'/docs')
  status,body=self.rpc('/design/mcp','tools/call',{'name':'search_docs','arguments':{'query':'MCP','limit':5}})
  self.assertIn('error',body);self.assertEqual(len(self.up.seen),1)
 def test_multiline_sse_matched_by_id(self):
  status,body=self.rpc('/docs/mcp','tools/call',{'name':'search_docs','arguments':{'query':'MCP','limit':5}})
  self.assertEqual(body['id'],7);self.assertEqual(body['result']['content'][0]['text'],'ok')
 def test_paginated_tool_list_fails_explicitly(self):
  self.up.mode='paged';status,body=self.rpc('/docs/mcp','tools/list',{})
  self.assertEqual(body['error']['code'],-32603);self.assertEqual(self.records()[-1]['outcome'],'pagination_unsupported')
 def test_decoder_joins_data_lines(self):
  msgs=rr.decode_messages(b'data: {"id":1,\ndata: "result":{}}\n\n','text/event-stream')
  self.assertEqual(msgs,[{'id':1,'result':{}}])

class HostControl(unittest.TestCase):
 """host.mjs against a fake multi-line SSE MCP server; setup timed separately, failures sanitized."""
 def run_host(self,mode='ok',bad_init=False):
  class H(Upstream):
   def do_POST(self):
    if bad_init:
     body=json.loads(self.rfile.read(int(self.headers['Content-Length'])));return self.sse({'jsonrpc':'2.0','id':body.get('id'),'result':{}})
    n=int(self.headers['Content-Length']);raw=self.rfile.read(n);body=json.loads(raw)
    self.server.seen.append(body)
    if 'id' not in body:self.send_response(202);self.send_header('Content-Length','0');self.end_headers();return
    if body['method']=='initialize':return self.sse({'jsonrpc':'2.0','id':body['id'],'result':{'protocolVersion':'2025-03-26','capabilities':{}}})
    name=body['params']['name'];a=body['params']['arguments']
    txt={'search_library':json.dumps({'results':[{'ref':'a'}]}),'search_memory':json.dumps({'result':'{"results":[{"id":"m"}]}'}),
         'search_openai_docs':json.dumps({'hits':[{'url':'https://developers.openai.com/x'}]}),'search_docs_by_lang_chain':'Page: oss/a',
         'search_docs':'**URL:** https://platform.claude.com/docs/a'}.get(name,json.dumps(a)+' Keyboard')
    if self.server.mode=='tool_error' and name=='search_docs':return self.sse({'jsonrpc':'2.0','id':body['id'],'result':{'isError':True,'content':[{'type':'text','text':'SECRET-BODY'}]}})
    self.sse({'jsonrpc':'2.0','id':body['id'],'result':{'content':[{'type':'text','text':txt}]}})
  s=serve(H);s.mode=mode
  try:
   sources={k:{'url':f'http://127.0.0.1:{s.server_port}/{k}'} for k in pb.SOURCES}
   r=subprocess.run([pb.NODE,str(pb.ROOT/'execution/publicdocs/host.mjs')],input=json.dumps({'level':'medium','sources':sources}),capture_output=True,text=True,timeout=30)
   return r,s.seen
  finally:s.shutdown();s.server_close()
 def test_success_unique_ids_and_split_timing(self):
  r,seen=self.run_host();out=json.loads(r.stdout)
  self.assertTrue(out['ok'],out);self.assertIn('setup_ms',out);self.assertIn('workflow_ms',out)
  ids=[b['id'] for b in seen if 'id' in b];self.assertEqual(len(ids),len(set(ids)))
  self.assertEqual(len(out['calls']),len(pb.planned_calls('medium',out['value'])))
  self.assertIsNone(pb.schema_error(out['value'],'medium'))
 def test_tool_failure_keeps_partial_meters_without_body(self):
  r,_=self.run_host('tool_error');out=json.loads(r.stdout)
  self.assertFalse(out['ok']);self.assertEqual(out['error']['phase'],'workflow')
  self.assertIn({'source':'docs','name':'search_docs','outcome':'tool_error'},[{k:c[k] for k in ('source','name','outcome')} for c in out['calls']])
  self.assertNotIn('SECRET-BODY',r.stdout)
 def test_invalid_initialize_rejected_in_setup(self):
  r,_=self.run_host(bad_init=True);out=json.loads(r.stdout)
  self.assertFalse(out['ok']);self.assertEqual(out['error']['phase'],'setup');self.assertNotEqual(r.returncode,0)

GOOD={'library':{'unique_count':1,'selected':[{'id':'a'}]},'memory':{'unique_count':1,'selected':[{'id':'m'}]},
      **{s:{'unique_count':1,'selected':[{'id':'u','label':'u','url':'u','detail':{'id_present':True,'has_keyboard':False,'has_accessibility':False}}]} for s in pb.DOCS}}

class ProgramReceipts(unittest.TestCase):
 def test_strict_scalars(self):
  bad=json.loads(json.dumps(GOOD));bad['openai']['selected'][0]['detail']['id_present']=1
  self.assertTrue(bad==GOOD);self.assertFalse(pb.strict_equal(bad,GOOD))
  self.assertEqual(pb.schema_error(bad,'medium'),'openai.selected[0].detail')
  self.assertIsNone(pb.schema_error(GOOD,'medium'))
  zero=json.loads(json.dumps(GOOD));zero['memory']={'unique_count':0,'selected':[]}
  self.assertEqual(pb.schema_error(zero,'medium'),'memory.unique_count')
 def test_deviation_and_failure_recorded_not_raised(self):
  calls=[{'source':'x','name':'y','outcome':'success','ms':1,'bytes':1}]*4
  row=pb.evaluate('medium','direct program',{'ok':True,'value':GOOD,'calls':calls,'setup_ms':1,'workflow_ms':2,'process_ms':3},GOOD)
  self.assertTrue(row['completed']);self.assertFalse(row['call_count_ok']);self.assertEqual(row['expected_source_calls'],8)
  self.assertEqual(row['deviation']['observed'],4);self.assertTrue(row['matches_baseline'])
  row=pb.evaluate('small','executor code',{'ok':False,'error':{'phase':'execute','name':'GatewayExecutionFailed','code':'ToolCallFailed/502'},'calls':calls[:2]},None)
  self.assertFalse(row['completed']);self.assertEqual(len(row['calls']),2);self.assertEqual(row['failure']['code'],'ToolCallFailed/502')
 def test_vacuous_and_short_runs_rejected(self):
  self.assertFalse(pb.summarize([],{},pb.LEVELS,0)['complete']);self.assertFalse(pb.summarize([],{},pb.LEVELS,0)['all_match'])
  with self.assertRaises(SystemExit):pb.run(1)
  with self.assertRaises(SystemExit):pm.run(['small'],1)
 def test_gateway_failure_sanitized(self):
  class C:
   def call(self,n,a):return {'structuredContent':{'status':'completed','execution':{'ok':False,'error':{'kind':'ToolFailure','message':'ToolCallFailed (HTTP 502): SECRET-BODY'},'toolCalls':[{'name':'docs-pilot.search_docs','outcome':'failure','durationMs':5}]}}}
  g=pb.Gateway();g.client=C();r=g.run('small')
  self.assertFalse(r['ok']);self.assertEqual(r['error']['code'],'ToolCallFailed/502');self.assertNotIn('SECRET',json.dumps(r))
  self.assertEqual(r['calls'],[{'name':'docs-pilot.search_docs','outcome':'failure','ms':5}])

PLAN=[['library','search_library',{'query':'dashboard','limit':10}],['memory','search_memory',{'query':'design preferences'}],
      ['openai','search_openai_docs',{'query':'MCP','limit':5}],['langchain','search_docs_by_lang_chain',{'query':'MCP tools'}],['docs','search_docs',{'query':'MCP','limit':5}]]
SMALL={'library':{'unique_count':1,'selected':[{'id':'a'}]},'memory':{'unique_count':1,'selected':[{'id':'m'}]},
       **{s:{'unique_count':1,'selected':[{'id':'u','label':'u','url':'u'}]} for s in pb.DOCS}}

def audit_for(plan,outcome='success'):
 return [{'method':'tools/call','route':'/'+pb.PORTS[s]+'/mcp','tool':n,'args_sha256':rr.args_sha256(a),'outcome':outcome} for s,n,a in plan]

class ModelProof(unittest.TestCase):
 def setUp(self):
  self.dir=Path(tempfile.mkdtemp());self.root=pm.project_dir(self.dir/'cwd'/'small-direct-0')
 def log(self,events):
  p=self.dir/'run.jsonl';p.write_text('\n'.join(json.dumps(e) for e in events));return p
 def use(self,i,name,inp):return {'type':'assistant','message':{'content':[{'type':'tool_use','id':i,'name':name,'input':inp}]}}
 def res(self,i,payload,err=False):
  return {'type':'user','message':{'content':[{'type':'tool_result','tool_use_id':i,'is_error':err,'content':json.dumps(payload)}]},'tool_use_result':{'structuredContent':payload} if isinstance(payload,dict) else payload}
 def final(self,answer):return {'type':'result','subtype':'success','is_error':False,'result':json.dumps(answer),'usage':{}}
 init={'type':'system','subtype':'init','session_id':'s','tools':['mcp__executor_pilot__resume']}
 def direct_events(self,plan=PLAN,answer=SMALL):
  ev=[self.init]
  for i,(s,n,a) in enumerate(plan):ev+=[self.use(f't{i}',f'mcp__{s}__{n}',a),self.res(f't{i}',{'ok':1})]
  return ev+[self.final(answer)]
 def test_direct_pass_requires_audit_and_inputs(self):
  row=pm.verify(self.log(self.direct_events()),'direct','small',SMALL,PLAN,self.root,audit_for(PLAN),0)
  self.assertEqual(row['status'],'passed',row['failure_reasons'])
  row=pm.verify(self.log(self.direct_events()),'direct','small',SMALL,PLAN,self.root,[],0)
  self.assertFalse(row['passed']);self.assertIn('audit_unproved',row['failure_reasons'])
 def test_answer_equality_alone_is_not_proof(self):
  row=pm.verify(self.log([self.init,self.final(SMALL)]),'direct','small',SMALL,PLAN,self.root,audit_for(PLAN),0)
  self.assertIn('native_inputs_unproved',row['failure_reasons'])
  bent=PLAN[:4]+[['docs','search_docs',{'query':'private text','limit':5}]]
  row=pm.verify(self.log(self.direct_events(bent)),'direct','small',SMALL,PLAN,self.root,audit_for(bent),0)
  self.assertFalse(row['passed']);self.assertEqual(len(row['audit']['unexpected']),1)
 def test_retries_and_failures_classified(self):
  rec=audit_for(PLAN[:1],'transport_error')+audit_for(PLAN)
  proof=pm.audit_proof(rec,[pm.fingerprint(*c) for c in PLAN])
  self.assertTrue(proof['proved']);self.assertEqual(proof['retries'],1);self.assertEqual(proof['failed_attempts'],1)
 def test_gateway_needs_successful_execute_matching_answer(self):
  calls=[{'name':f'{pb.NAMES[s]}.{n}','outcome':'success'} for s,n,_ in PLAN]
  def ev(value):return [self.init,self.use('e','mcp__executor_pilot__execute',{'code':'...'}),self.res('e',{'status':'completed','execution':{'ok':True,'value':value,'toolCalls':calls}}),self.final(SMALL)]
  row=pm.verify(self.log(ev(SMALL)),'gateway','small',SMALL,PLAN,self.root,audit_for(PLAN),0)
  self.assertEqual(row['status'],'passed',row['failure_reasons']);self.assertEqual(row['inventory_outside_allowlist'],['mcp__executor_pilot__resume'])
  edited=json.loads(json.dumps(SMALL));edited['openai']['selected'][0]={'id':'u'}
  row=pm.verify(self.log(ev(edited)),'gateway','small',SMALL,PLAN,self.root,audit_for(PLAN),0)
  self.assertIn('gateway_execute_unproved',row['failure_reasons'])
 def test_read_scope(self):
  inside=str(self.root/'0b9e/tool-results/toolu_1.json')
  self.assertTrue(pm.within(inside,self.root))
  for p in [str(self.dir/'small-0-baseline.json'),str(self.root/'0b9e/other.json'),str(self.root)+'/../x/tool-results/a',
            str(self.root/'0b9e/tool-results/../../../report.json'),'/etc/passwd','relative/tool-results/a']:
   self.assertFalse(pm.within(p,self.root),p)
  rule=pm.read_rule(self.root);self.assertTrue(rule.startswith('Read(//'));self.assertTrue(rule.endswith('/*/tool-results/**)'))
  ev=self.direct_events();ev.insert(1,self.use('r','Read',{'file_path':str(self.dir/'small-0-baseline.json')}));ev.insert(2,self.res('r','x'))
  row=pm.verify(self.log(ev),'direct','small',SMALL,PLAN,self.root,audit_for(PLAN),0)
  self.assertIn('read_outside_tool_results',row['failure_reasons'])
  ev=self.direct_events();ev.insert(1,self.use('r','Read',{'file_path':inside}));ev.insert(2,self.res('r','x'))
  self.assertEqual(pm.verify(self.log(ev),'direct','small',SMALL,PLAN,self.root,audit_for(PLAN),0)['status'],'passed')
 def test_persisted_output_outside_grant_is_setup_limited(self):
  ev=self.direct_events();ev[2]=self.res('t0','Output too large. Full output saved to: /tmp/elsewhere/tool-results/a.json')
  self.assertEqual(pm.verify(self.log(ev),'direct','small',SMALL,PLAN,self.root,audit_for(PLAN),0)['status'],'setup_limited')
 def test_project_dir_encoding_matches_observed_cli_layout(self):
  self.assertEqual(pm.project_dir(Path('/Users/u./p/executor-pilot/.tmp/m/20261117T075424Z-1')).name,'-Users-u--p-executor-pilot--tmp-m-20261117T075424Z-1')

if __name__=='__main__':unittest.main()
