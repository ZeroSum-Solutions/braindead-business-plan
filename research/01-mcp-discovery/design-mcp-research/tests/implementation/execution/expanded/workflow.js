// Same algorithm in the host control and Executor. call(source, tool, args) returns MCP data.
async function research(call, level) {
  function unwrap(r) {
    if (r.isError) throw new Error('Source tool failed');
    if (r.structuredContent !== undefined) return r.structuredContent;
    const text = r.content.filter(x=>x.type==='text').map(x=>x.text).join('\n');
    try { return JSON.parse(text); } catch { return text; }
  }
  const tasks=[['library','search_library',{query:'dashboard',limit:10}],
    ['memory','search_memory',{query:'design preferences'}],
    ['refero','refero_search_screens',{query:'dashboard',platform:'web',response_format:'json'}],
    ['motion','60fps_search_shots',{query:'search filter',limit:5,response_format:'json'}],
    ['docs','search_docs',{query:'MCP',limit:5}]];
  if(level==='large') tasks.push(
    ['library','search_library',{query:'search',limit:10}],['library','search_library',{query:'design system',limit:10}],
    ['refero','refero_search_screens',{query:'search',platform:'web',response_format:'json'}],
    ['refero','refero_search_screens',{query:'settings',platform:'web',response_format:'json'}],
    ['motion','60fps_search_shots',{query:'navigation transition',limit:5,response_format:'json'}],
    ['motion','60fps_search_shots',{query:'settings toggle',limit:5,response_format:'json'}],
    ['docs','search_docs',{query:'tool search',limit:5}],['docs','search_docs',{query:'programmatic tool calling',limit:5}]);
  const groups={library:[],memory:[],refero:[],motion:[],docs:[]};
  const responses=await Promise.all(tasks.map(async ([source,name,args])=>({source,data:unwrap(await call(source,name,args))})));
  for(const {source,data} of responses){
    if(source==='library')groups.library.push(...data.results.map(x=>({id:x.ref||x.path})));
    if(source==='memory')groups.memory.push(...JSON.parse(data.result).results.map(x=>({id:x.id})));
    if(source==='refero')groups.refero.push(...data.records.map(x=>({id:x.uuid,label:x.site.name,url:x.refero_url})));
    if(source==='motion')groups.motion.push(...data.results.map(x=>({id:x.slug,label:x.title,url:x.shotUrl})));
    if(source==='docs'){
      const re=/^\*\*URL:\*\* (https:\/\/platform\.claude\.com\/docs\/[^\s]+)$/gm;
      let m;while((m=re.exec(data))!==null)groups.docs.push({id:m[1],label:m[1].split('/').pop(),url:m[1]});
    }
  }
  const result={};
  for(const source of Object.keys(groups)){
    const map={};for(const x of groups[source])map[x.id]=x;
    const rows=Object.values(map).sort((a,b)=>a.id<b.id?-1:a.id>b.id?1:0);
    result[source]={unique_count:rows.length,selected:rows.slice(0,level==='large'?3:2)};
  }
  if(level!=='small'){
    const jobs=[];
    for(const source of ['refero','motion','docs'])for(const row of result[source].selected){
      const name={refero:'refero_get_screen',motion:'60fps_get_shot',docs:'get_doc'}[source];
      const args=source==='refero'?{screen_id:row.id,response_format:'json'}:source==='motion'?{slug:row.id,response_format:'json'}:{path:row.id};
      jobs.push((async()=>{const raw=unwrap(await call(source,name,args));
        const text=typeof raw==='string'?raw:JSON.stringify(raw);
        // Read actual detail payloads, reduce them before they reach model context.
        row.detail={id_present:text.includes(row.id),has_keyboard:/keyboard/i.test(text),has_accessibility:/accessibility/i.test(text)};
      })());
    }
    await Promise.all(jobs);
  }
  return result;
}
