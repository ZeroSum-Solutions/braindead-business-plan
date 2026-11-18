// Local programmatic control: same workflow, JSON-RPC reads and reductions as Executor.
import fs from 'node:fs';
const task=JSON.parse(fs.readFileSync(0,'utf8'));
const runtime=new Function(fs.readFileSync(new URL('./workflow.js',import.meta.url),'utf8')+';return research;')();
const meters=[];
async function call(source,name,args){
 const started=performance.now();const config=task.sources[source];
 const r=await fetch(config.url,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json, text/event-stream',...(config.headers||{})},body:JSON.stringify({jsonrpc:'2.0',id:1,method:'tools/call',params:{name,arguments:args}})});
 if(!r.ok)throw new Error('Source HTTP '+r.status);
 const text=await r.text();const events=text.split('\n').filter(x=>x.startsWith('data: '));
 const msg=JSON.parse(events.length?events[events.length-1].slice(6):text);
 if(msg.error)throw new Error('Source RPC '+msg.error.code);
 if(msg.result?.isError)throw new Error('Source tool error');
 meters.push({source,name,ms:performance.now()-started,bytes:Buffer.byteLength(JSON.stringify(msg.result))});
 return msg.result;
}
const started=performance.now();
try{const value=await runtime(call,task.level);console.log(JSON.stringify({ok:true,value,ms:performance.now()-started,calls:meters}));}
catch(e){console.log(JSON.stringify({ok:false,error:String(e),ms:performance.now()-started,calls:meters}));process.exitCode=1;}
