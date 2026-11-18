// Local programmatic control: same workflow, JSON-RPC reads and reductions as Executor.
// setup_ms = five source initializations; workflow_ms starts after setup. Credentials stay in memory.
// Output carries sanitized meters only: source, tool, outcome, code, ms, bytes. Never bodies or queries.
import fs from 'node:fs';
const task=JSON.parse(fs.readFileSync(0,'utf8'));
const runtime=new Function(fs.readFileSync(new URL('./workflow.js',import.meta.url),'utf8')+';return research;')();
const TIMEOUT_MS=65000;
const meters=[];let nextId=1;
class SourceError extends Error{constructor(outcome,code){super(outcome+(code===undefined?'':' '+code));this.name='SourceError';this.outcome=outcome;this.code=code;}}
const SAFE=new Set(['SourceError','WorkflowShapeError']);
function decode(text,contentType,id){
  let messages;
  try{
    if(!/text\/event-stream/i.test(contentType||'')&&!/^\s*(event|data|id|retry):/.test(text))messages=[JSON.parse(text)];
    else messages=text.split(/\r?\n\r?\n/).map(block=>block.split(/\r?\n/).filter(l=>l.startsWith('data:')).map(l=>l.startsWith('data: ')?l.slice(6):l.slice(5))).filter(d=>d.length).map(d=>JSON.parse(d.join('\n')));
  }catch{throw new SourceError('protocol','malformed_json');}
  const msg=messages.reverse().find(m=>m&&m.id===id);
  if(!msg)throw new SourceError('protocol','no_matching_id');
  return msg;
}
async function post(config,body){
  try{return await fetch(config.url,{signal:AbortSignal.timeout(TIMEOUT_MS),method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json, text/event-stream',...(config.headers||{})},body:JSON.stringify(body)});}
  catch(e){throw new SourceError('transport',e.name);}
}
async function rpc(config,method,params){
  const id=nextId++;const r=await post(config,{jsonrpc:'2.0',id,method,params});
  if(!r.ok){await r.text().catch(()=>{});throw new SourceError('http',r.status);}
  if(method==='initialize'){const session=r.headers.get('mcp-session-id');if(session)config.headers={...(config.headers||{}),'Mcp-Session-Id':session};}
  const msg=decode(await r.text(),r.headers.get('content-type'),id);
  if(msg.error)throw new SourceError('rpc',typeof msg.error.code==='number'?msg.error.code:'unknown');
  return msg.result;
}
async function call(source,name,args){
  const started=performance.now();
  try{
    const result=await rpc(task.sources[source],'tools/call',{name,arguments:args});
    if(!result||typeof result!=='object')throw new SourceError('protocol','no_result');
    if(result.isError)throw new SourceError('tool_error');
    meters.push({source,name,outcome:'success',ms:performance.now()-started,bytes:Buffer.byteLength(JSON.stringify(result))});
    return result;
  }catch(e){meters.push({source,name,outcome:e.outcome||'transport',code:e.code??null,ms:performance.now()-started});throw e;}
}
async function initialize(source,config){
  const result=await rpc(config,'initialize',{protocolVersion:'2025-03-26',capabilities:{},clientInfo:{name:'pilot-control',version:'3'}});
  if(!result||typeof result.protocolVersion!=='string')throw new SourceError('protocol','initialize_invalid');
  const r=await post(config,{jsonrpc:'2.0',method:'notifications/initialized',params:{}});
  await r.text().catch(()=>{});
  if(!r.ok)throw new SourceError('http',r.status);
}
const safeError=(e,phase)=>({phase,name:e?.name||'Error',...(SAFE.has(e?.name)?{message:e.message}:{})});
async function main(){
  const setupStarted=performance.now();
  try{await Promise.all(Object.entries(task.sources).map(([s,c])=>initialize(s,c)));}
  catch(e){return {ok:false,error:safeError(e,'setup'),setup_ms:performance.now()-setupStarted,calls:meters};}
  const setup_ms=performance.now()-setupStarted;
  const started=performance.now();
  try{const value=await runtime(call,task.level);return {ok:true,value,setup_ms,workflow_ms:performance.now()-started,calls:meters};}
  catch(e){return {ok:false,error:safeError(e,'workflow'),setup_ms,workflow_ms:performance.now()-started,calls:meters};}
}
const out=await main();
console.log(JSON.stringify(out));
if(!out.ok)process.exitCode=1;
