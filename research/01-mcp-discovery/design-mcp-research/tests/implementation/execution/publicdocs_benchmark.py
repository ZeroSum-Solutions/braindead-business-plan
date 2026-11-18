"""Five-source live read-only program benchmark.

Raw source payloads stay in process memory. Persisted receipts hold reduced values, sanitized per-call
meters (source/tool/outcome/code/ms/bytes) and failure classes; never queries, bodies or credentials.
"""
import argparse,hashlib,json,os,re,subprocess,time
from mcp_client import MCP,RESOURCE,oauth,unwrap,vault,ROOT
NODE='/Users/zero-suminc./.local/share/mise/installs/node/24/bin/node'
NAMES={'library':'zs-design-pilot','memory':'zs-memory-pilot','openai':'openai-pilot','langchain':'langchain-pilot','docs':'docs-pilot'}
PORTS={'library':'design','memory':'memory','openai':'openai','langchain':'langchain','docs':'docs'}
SOURCES=tuple(NAMES)
LEVELS=('small','medium','large')
DOCS=('openai','langchain','docs')
WORKFLOW=(ROOT/'execution/publicdocs/workflow.js').read_text()
GATEWAY_SAMPLE_LIFETIME=600
LIFECYCLE={'direct program':'Fresh Node process per sample; five source sessions initialized in setup_ms; workflow_ms starts after setup; process_ms is whole-process wall time.',
           'executor code':'One initialized Executor MCP client reused; OAuth refresh and any client re-initialization happen in setup_ms outside the timed execute; workflow_ms is the execute round trip.'}
DEFINITION=('Same JS algorithm, bounded concurrency (4) and search/detail calls. Host direct program is a latency control, not a model-native MCP run. '
            'Lifecycles differ (see lifecycle); workflow_ms values are not equal-boundary measurements and process_ms is reported separately. '
            'Source-call budget derives from each sample\'s own selections (plannedCalls). Pair-local baseline captured per level and repeat. '
            'Endpoint bytes are payload proxies, not tokens. Native memory in model runs uses an extra stdio proxy (source_bridge.py + mcp-remote).')

def config():
 return {n:{'url':f'http://127.0.0.1:14465/{route}/mcp',**({'headers':{'Authorization':'Bearer '+vault('zs_memory_token_codex')}} if n=='memory' else {})} for n,route in PORTS.items()}

def node_eval(tail):
 r=subprocess.run([NODE,'--input-type=module'],input=WORKFLOW+'\n'+tail,capture_output=True,text=True,timeout=30)
 if r.returncode:raise RuntimeError('Workflow plan evaluation failed')
 return json.loads(r.stdout)

def planned_calls(level,value):
 """Exact [source, tool, args] list that research(level) performs for this reduced result."""
 return node_eval(f'console.log(JSON.stringify(plannedCalls({json.dumps(level)},{json.dumps(value)})));')

def strict_equal(a,b):
 """JSON equality that distinguishes bool from int (Python treats True == 1)."""
 if type(a) is not type(b):return False
 if isinstance(a,dict):return a.keys()==b.keys() and all(strict_equal(a[k],b[k]) for k in a)
 if isinstance(a,list):return len(a)==len(b) and all(strict_equal(x,y) for x,y in zip(a,b))
 return a==b

def schema_error(value,level):
 """Return a data-free path for the first schema violation, or None."""
 if level not in LEVELS:return 'level'
 if not isinstance(value,dict) or set(value)!=set(SOURCES):return 'sources'
 cap=3 if level=='large' else 2
 for s in SOURCES:
  g=value[s]
  if not isinstance(g,dict) or set(g)!={'unique_count','selected'}:return s
  n=g['unique_count'];rows=g['selected']
  if type(n) is not int or n<1:return s+'.unique_count'
  if not isinstance(rows,list) or len(rows)!=min(n,cap):return s+'.selected'
  keys={'id'} if s not in DOCS else ({'id','label','url'} if level=='small' else {'id','label','url','detail'})
  ids=[]
  for i,row in enumerate(rows):
   where=f'{s}.selected[{i}]'
   if not isinstance(row,dict) or set(row)!=keys:return where
   if any(type(row[k]) is not str or not row[k] for k in ('id','label','url') if k in row):return where
   if 'detail' in row and (not isinstance(row['detail'],dict) or set(row['detail'])!={'id_present','has_keyboard','has_accessibility'} or any(type(v) is not bool for v in row['detail'].values())):return where+'.detail'
   ids.append(row['id'])
  if ids!=sorted(set(ids)):return s+'.order'
 return None

def sha256_text(text):return hashlib.sha256(text.encode()).hexdigest()

def direct(level,sources):
 """Run the host control; always returns a dict (ok False on any failure) with partial meters."""
 t=time.monotonic()
 try:r=subprocess.run([NODE,str(ROOT/'execution/publicdocs/host.mjs')],input=json.dumps({'level':level,'sources':sources}),capture_output=True,text=True,timeout=180)
 except subprocess.TimeoutExpired:return {'ok':False,'error':{'phase':'process','name':'HostTimeout'},'calls':[],'process_ms':(time.monotonic()-t)*1000}
 try:out=json.loads(r.stdout.strip().splitlines()[-1])
 except (IndexError,ValueError):out={'ok':False,'error':{'phase':'process','name':'HostOutputUnreadable','exit':r.returncode},'calls':[]}
 if r.returncode and out.get('ok'):out={**out,'ok':False,'error':{'phase':'process','name':'HostExit','exit':r.returncode}}
 out['process_ms']=(time.monotonic()-t)*1000
 return out

def program(level):
 return WORKFLOW+'\nreturn await research((s,n,a)=>tools['+json.dumps(NAMES)+'[s]][n](a),'+json.dumps(level)+');'

def executor_error_code(message):
 m=re.match(r'([A-Za-z]+) \(HTTP (\d{3})\)',message or '')
 return f'{m.group(1)}/{m.group(2)}' if m else None

class Gateway:
 """Executor client; credentials and client re-init stay outside the timed execute."""
 def __init__(self):self.client=None;self.token=None
 def ready(self):
  bundle=oauth(min_lifetime=GATEWAY_SAMPLE_LIFETIME)
  reinit=self.client is None or bundle['access_token']!=self.token
  if reinit:self.client=MCP(RESOURCE,{'Authorization':'Bearer '+bundle['access_token']});self.token=bundle['access_token']
  return reinit
 def run(self,level):
  t=time.monotonic()
  try:r=self.client.call('execute',{'code':program(level)})
  except Exception as error:return {'ok':False,'error':{'phase':'transport','name':type(error).__name__,**({'message':str(error)[:80]} if isinstance(error,RuntimeError) else {})},'calls':[],'workflow_ms':(time.monotonic()-t)*1000}
  ms=(time.monotonic()-t)*1000
  try:p=unwrap(r)
  except Exception as error:return {'ok':False,'error':{'phase':'result','name':type(error).__name__},'calls':[],'workflow_ms':ms}
  x=p.get('execution') if isinstance(p,dict) else None
  x=x if isinstance(x,dict) else {}
  calls=[{'name':c.get('name'),'outcome':c.get('outcome'),'ms':c.get('durationMs')} for c in x.get('toolCalls',[]) if isinstance(c,dict)]
  if not isinstance(p,dict) or p.get('status')!='completed' or x.get('ok') is not True:
   err=x.get('error') if isinstance(x.get('error'),dict) else {}
   return {'ok':False,'error':{'phase':'execute','name':'GatewayExecutionFailed','status':p.get('status') if isinstance(p,dict) else None,'kind':err.get('kind'),'code':executor_error_code(err.get('message'))},'calls':calls,'workflow_ms':ms}
  return {'ok':True,'value':x.get('value'),'workflow_ms':ms,'calls':calls,'endpoint_bytes':len(json.dumps(r,separators=(',',':')).encode())}

def call_ok(c):return c.get('outcome')=='success'

def evaluate(level,mode,r,baseline):
 """Build a sample row; failures, schema faults and call-count deviations are recorded, not raised."""
 row={'level':level,'mode':mode,'lifecycle':LIFECYCLE[mode],'completed':False,'calls':r.get('calls',[]),
      **{k:r[k] for k in ('setup_ms','workflow_ms','process_ms') if k in r}}
 if not r.get('ok'):row['failure']=r.get('error');return row
 value=r['value'];fault=schema_error(value,level)
 if fault:row['failure']={'phase':'schema','name':'SchemaMismatch','path':fault};return row
 expected=len(planned_calls(level,value));count=len(r['calls'])
 row.update(completed=True,value=value,source_calls=count,expected_source_calls=expected,
            call_count_ok=count==expected and all(call_ok(c) for c in r['calls']),
            matches_baseline=None if baseline is None else strict_equal(value,baseline),
            returned_value_bytes=len(json.dumps(value,separators=(',',':')).encode()),
            endpoint_bytes=sum(c.get('bytes',0) for c in r['calls']) if mode=='direct program' else r.get('endpoint_bytes'))
 if not row['call_count_ok']:row['deviation']={'name':'CallCountDeviation','observed':count,'expected':expected,'non_success':sum(not call_ok(c) for c in r['calls'])}
 return row

def summarize(rows,baselines,levels,repeats):
 expected=len(levels)*repeats*2
 complete=len(rows)==expected and expected>0 and all(r['completed'] for r in rows)
 return {'expected_samples':expected,'recorded_samples':len(rows),'complete':complete,
         'all_match':complete and all(r.get('matches_baseline') is True for r in rows),
         'all_call_counts_ok':complete and all(r.get('call_count_ok') for r in rows),
         'baseline_failures':sum(not b['ok'] for b in baselines.values())}

def run(repeats,levels=LEVELS):
 if repeats<2:raise SystemExit('--repeats must be at least 2')
 if not levels or set(levels)-set(LEVELS):raise SystemExit('levels must be a non-empty subset of '+','.join(LEVELS))
 os.umask(0o077);folder=ROOT/'.tmp/publicdocs-runs'/f"{time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())}-{os.getpid()}";folder.mkdir(parents=True)
 sources=config();gateway=Gateway();rows=[];baselines={}
 def save():
  (folder/'samples.json').write_text(json.dumps(rows,indent=2));(folder/'baselines.json').write_text(json.dumps(baselines,indent=2))
 for level in levels:
  for repeat in range(repeats):
   b=direct(level,sources);fault=None if not b.get('ok') else schema_error(b['value'],level)
   ok=bool(b.get('ok')) and fault is None
   baselines[f'{level}-{repeat}']={'ok':ok,**({'value':b['value'],'sha256':sha256_text(json.dumps(b['value'],sort_keys=True))} if ok else {'failure':b.get('error') or {'phase':'schema','path':fault},'calls':b.get('calls',[])})}
   baseline=b['value'] if ok else None
   for mode in (['direct program','executor code'] if repeat%2==0 else ['executor code','direct program']):
    if mode=='direct program':r=direct(level,sources)
    else:
     t=time.monotonic()
     try:reinit=gateway.ready();setup_ms=(time.monotonic()-t)*1000;r=gateway.run(level);r.update(setup_ms=setup_ms,client_reinitialized=reinit)
     except Exception as error:r={'ok':False,'error':{'phase':'setup','name':type(error).__name__},'calls':[],'setup_ms':(time.monotonic()-t)*1000}
    row={'repeat':repeat,**evaluate(level,mode,r,baseline),'baseline_key':f'{level}-{repeat}','baseline_available':baseline is not None}
    if mode=='executor code' and 'client_reinitialized' in r:row['client_reinitialized']=r['client_reinitialized']
    rows.append(row);save()
    print(json.dumps({k:row.get(k) for k in ['level','repeat','mode','completed','workflow_ms','source_calls','expected_source_calls','matches_baseline','failure','deviation']}),flush=True)
 report={**summarize(rows,baselines,levels,repeats),'baselines':baselines,'samples':rows,'lifecycle':LIFECYCLE,'definition':DEFINITION}
 (folder/'report.json').write_text(json.dumps(report,indent=2));print('report',folder/'report.json',flush=True)
 return folder

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--repeats',type=int,default=3);p.add_argument('--levels',nargs='+',default=list(LEVELS));a=p.parse_args();run(a.repeats,a.levels)
