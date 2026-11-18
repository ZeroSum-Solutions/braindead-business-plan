// Permitted-source version: owned metadata + official public docs.
// Same algorithm in the host control and Executor. call(source, tool, args) returns MCP data.
// plannedCalls(level, result) lists the exact source calls research() makes for that result.
// Executor's interpreter does not support class declarations.
function shapeFail(message){ const error=new Error(message); error.name='WorkflowShapeError'; throw error; }
function searchTasks(level) {
  if(!['small','medium','large'].includes(level)) shapeFail('Unknown level');
  const tasks=[['library','search_library',{query:'dashboard',limit:10}],
    ['memory','search_memory',{query:'design preferences'}],
    ['openai','search_openai_docs',{query:'MCP',limit:5}],
    ['langchain','search_docs_by_lang_chain',{query:'MCP tools'}],
    ['docs','search_docs',{query:'MCP',limit:5}]];
  if(level==='large') tasks.push(
    ['library','search_library',{query:'search',limit:10}],['library','search_library',{query:'design system',limit:10}],
    ['openai','search_openai_docs',{query:'tool search',limit:5}],
    ['openai','search_openai_docs',{query:'structured outputs',limit:5}],
    ['langchain','search_docs_by_lang_chain',{query:'tool calling'}],
    ['langchain','search_docs_by_lang_chain',{query:'structured output'}],
    ['docs','search_docs',{query:'tool search',limit:5}],['docs','search_docs',{query:'programmatic tool calling',limit:5}]);
  return tasks;
}
function detailCall(source,row) {
  const name={openai:'fetch_openai_doc',langchain:'query_docs_filesystem_docs_by_lang_chain',docs:'get_doc'}[source];
  const args=source==='openai'?{url:row.id}:source==='langchain'?{command:'head -100 /'+row.id+'.mdx'}:{path:row.id};
  return [source,name,args];
}
function plannedCalls(level,result) {
  const calls=searchTasks(level);
  if(level!=='small')for(const source of ['openai','langchain','docs'])for(const row of result[source].selected)calls.push(detailCall(source,row));
  return calls;
}
async function research(call, level) {
  function unwrap(r) {
    if (!r || typeof r!=='object') shapeFail('Source returned no result object');
    if (r.isError) shapeFail('Source tool failed');
    if (r.structuredContent !== undefined) return r.structuredContent;
    if (!Array.isArray(r.content)) shapeFail('Source result has no content');
    const text = r.content.filter(x=>x.type==='text').map(x=>x.text).join('\n');
    try { return JSON.parse(text); } catch { return text; }
  }
  const id=(x,source)=>{ if(typeof x!=='string'||!x) shapeFail('Missing record ID: '+source); return x; };
  const list=(x,source)=>{ if(!Array.isArray(x)) shapeFail('Unexpected '+source+' shape'); return x; };
  const tasks=searchTasks(level);
  const groups={library:[],memory:[],openai:[],langchain:[],docs:[]};
  async function map4(items, fn) { const out=[]; for(let i=0;i<items.length;i+=4) out.push(...await Promise.all(items.slice(i,i+4).map(fn))); return out; }
  const responses=await map4(tasks,async ([source,name,args])=>({source,data:unwrap(await call(source,name,args))}));
  for(const {source,data} of responses){
    if(source==='library')groups.library.push(...list(data?.results,source).map(x=>({id:id(x?.ref||x?.path,source)})));
    if(source==='memory'){if(typeof data?.result!=='string')shapeFail('Unexpected memory shape');
      let parsed;try{parsed=JSON.parse(data.result);}catch{shapeFail('Unparseable memory result');}
      groups.memory.push(...list(parsed?.results,source).map(x=>({id:id(x?.id,source)})));}
    if(source==='openai')groups.openai.push(...list(data?.hits,source).map(x=>{const u=id(x?.url_without_anchor||(typeof x?.url==='string'?x.url.split('#')[0]:''),source);return {id:u,label:u.split('/').pop(),url:u};}));
    if(source==='langchain'){if(typeof data!=='string'||!data.trim())shapeFail('Unexpected LangChain shape');const re=/^Page: ([a-zA-Z0-9/_-]+)$/gm;let m,n=0;while((m=re.exec(data))!==null){n++;groups.langchain.push({id:m[1],label:m[1].split('/').pop(),url:'https://docs.langchain.com/'+m[1]});}
      if(!n)shapeFail('Unrecognized LangChain search text');}
    if(source==='docs'){if(typeof data!=='string'||!data.trim())shapeFail('Unexpected Anthropic shape');
      const re=/^\*\*URL:\*\* (https:\/\/platform\.claude\.com\/docs\/[^\s]+)$/gm;
      let m,n=0;while((m=re.exec(data))!==null){n++;groups.docs.push({id:m[1],label:m[1].split('/').pop(),url:m[1]});}
      if(!n)shapeFail('Unrecognized Anthropic search text');
    }
  }
  const result={};
  for(const source of Object.keys(groups)){
    const map={};for(const x of groups[source])map[x.id]=x;
    const rows=Object.values(map).sort((a,b)=>a.id<b.id?-1:a.id>b.id?1:0);
    // Fixed evidence task: every source must contribute at least one record.
    if(!rows.length)shapeFail('Empty selection: '+source);
    result[source]={unique_count:rows.length,selected:rows.slice(0,level==='large'?3:2)};
  }
  if(level!=='small'){
    const jobs=[];
    for(const source of ['openai','langchain','docs'])for(const row of result[source].selected){
      const [,name,args]=detailCall(source,row);
      jobs.push(async()=>{const raw=unwrap(await call(source,name,args));
        const text=typeof raw==='string'?raw:JSON.stringify(raw);
        if(!text||!text.trim())shapeFail('Empty detail: '+source);
        // Read actual detail payloads, reduce them before they reach model context.
        row.detail={id_present:text.includes(row.id),has_keyboard:/keyboard/i.test(text),has_accessibility:/accessibility/i.test(text)};
      });
    }
    await map4(jobs,job=>job());
  }
  return result;
}
