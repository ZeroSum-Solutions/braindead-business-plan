"""Five-source live read-only benchmark; raw private payloads stay in process memory."""
import argparse,json,os,statistics,subprocess,time
from pathlib import Path
from mcp_client import executor,vault,unwrap,ROOT
NODE='/Users/zero-suminc./.local/share/mise/installs/node/24/bin/node'
NAMES={'library':'zs-design-pilot','memory':'zs-memory-pilot','refero':'refero-pilot','motion':'motion-pilot','docs':'docs-pilot'}
PORTS={'library':'design','memory':'memory','refero':'refero','motion':'motion','docs':'docs'}
EXPECTED={'small':5,'medium':11,'large':22}
WORKFLOW=(ROOT/'execution/expanded/workflow.js').read_text()
def config():
 return {n:{'url':f'http://127.0.0.1:14465/{route}/mcp',**({'headers':{'Authorization':'Bearer '+vault('zs_memory_token_codex')}} if n=='memory' else {})} for n,route in PORTS.items()}
def direct(level,sources):
 r=subprocess.run([NODE,str(ROOT/'execution/expanded/host.mjs')],input=json.dumps({'level':level,'sources':sources}),capture_output=True,text=True,timeout=180)
 if r.returncode:raise RuntimeError('Host workflow failed: '+r.stdout[:180])
 return json.loads(r.stdout)
def program(level):
 return WORKFLOW+'\nreturn await research((s,n,a)=>tools['+json.dumps(NAMES)+'[s]][n](a),'+json.dumps(level)+');'
def gateway(level,client):
 t=time.monotonic();r=client.call('execute',{'code':program(level)});p=unwrap(r);x=p.get('execution',{})
 if p.get('status')!='completed' or not x.get('ok'):
  (ROOT/'.tmp/expanded-last-failure.json').write_text(json.dumps(p,indent=2))
  raise RuntimeError('Gateway execution failed: '+str(x.get('error',{}).get('kind')))
 calls=x.get('toolCalls',[])
 if len(calls)!=EXPECTED[level] or any(c.get('outcome')!='success' for c in calls):raise RuntimeError('Inner call count or outcome differs')
 return {'ok':True,'value':x['value'],'ms':(time.monotonic()-t)*1000,'calls':[{k:c.get(k) for k in ['name','outcome','durationMs']} for c in calls],'endpoint_bytes':len(json.dumps(r,separators=(',',':')).encode())}
def run(repeats):
 raise RuntimeError("Historical Refero/60fps benchmark disabled: provider terms prohibit benchmarking. See docs/evidence/restricted-source-exclusion.md")
 os.umask(0o077);folder=ROOT/'.tmp/expanded-runs'/f"{time.strftime('%Y%m%dT%H%M%SZ',time.gmtime())}-{os.getpid()}";folder.mkdir(parents=True)
 sources=config();client=executor();rows=[];baselines={}
 for level in EXPECTED:
  baselines[level]=direct(level,sources)['value']
  (folder/'baselines.json').write_text(json.dumps(baselines,indent=2))
  for repeat in range(repeats):
   for mode in (['direct program','executor code'] if repeat%2==0 else ['executor code','direct program']):
    t=time.monotonic()
    try:
     r=direct(level,sources) if mode=='direct program' else gateway(level,client)
    except Exception as error:
     row={'level':level,'repeat':repeat,'mode':mode,'wall_ms':(time.monotonic()-t)*1000,'completed':False,'error_class':type(error).__name__,'matches_baseline':False}
     rows.append(row);(folder/'samples.json').write_text(json.dumps(rows,indent=2));print(json.dumps(row),flush=True);continue
    count=len(r['calls']);assert count==EXPECTED[level]
    row={'level':level,'repeat':repeat,'mode':mode,'completed':True,'wall_ms':(time.monotonic()-t)*1000,'workflow_ms':r['ms'],'source_calls':count,'matches_baseline':r['value']==baselines[level],'value':r['value'],'endpoint_bytes':sum(x['bytes'] for x in r['calls']) if mode=='direct program' else r['endpoint_bytes'],'returned_value_bytes':len(json.dumps(r['value'],separators=(',',':')).encode()),'calls':r['calls']}
    rows.append(row);(folder/'samples.json').write_text(json.dumps(rows,indent=2));print(json.dumps({k:row[k] for k in ['level','repeat','mode','wall_ms','source_calls','matches_baseline','endpoint_bytes']}),flush=True)
 report={'baselines':baselines,'samples':rows,'all_match':all(r['matches_baseline'] for r in rows),'definition':'Same JS algorithm, concurrency and search/detail calls. Host direct program is a latency control, not a model-native MCP run. Endpoint bytes are payload proxies, not tokens; reduced output equal in both modes.'}
 (folder/'report.json').write_text(json.dumps(report,indent=2));print('report',folder/'report.json',flush=True)
 return folder
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--repeats',type=int,default=3);a=p.parse_args();run(a.repeats)
