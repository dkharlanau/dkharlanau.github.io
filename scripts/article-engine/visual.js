/* Shared by the unattended compiler and the offline editor.
   Data is declarative, with no callbacks, HTML fields or runtime expressions. */
function dkVisualKit(measures, flow) {
  'use strict';
  const esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
  const supported=['table','bar','line','process','decision'];
  const plain=o=>o!==null&&typeof o==='object'&&!Array.isArray(o);
  const safeId=s=>typeof s==='string'&&/^[a-z][a-z0-9-]{0,55}$/.test(s);
  function check(ok,why){if(!ok)throw Error(why)}
  function validText(s,name,max){
    check(typeof s==='string'&&s.trim()&&s.length<=max,name+' is required (up to '+max+' characters).');
    check(!/[\u0000-\u0008\u000b-\u001f\u007f]|\{[{%]/.test(s),'Remove control characters or Liquid from '+name.toLowerCase()+'.');
  }
  function only(o,keys){
    for(const key of Object.keys(o)) check(keys.includes(key),'Unsupported field “'+key.slice(0,70)+'”.');
  }
  function evidence(s){
    check(plain(s),'Choose an identifiable source before exporting.');
    only(s,['id','title','url','release_scope']);
    validText(s.title,'Reference label',220);
    validText(s.url,'Source URL',1800);
    validText(s.release_scope,'Scope',240);
    let u;
    try{u=new URL(s.url)}catch{}
    check(u&&u.protocol==='https:'&&!u.username&&!u.password&&!/[\s\\<>{}"]/.test(s.url)&&/^https:\/\//.test(s.url),'Use a public HTTPS reference without credentials.');
    return s;
  }
  function render(b,sources={},prefix=''){
    check(plain(b),'Expected one visual object.');
    const {id,title,caption,kind,source,origin}=b;
    check(safeId(id),'Use a lowercase id with letters, numbers or hyphens, starting with a letter.');
    check(!prefix||safeId(prefix),'Use a valid page prefix.');
    check(supported.includes(kind),'Use table, bar, line, process or decision.');
    const graph=kind==='process'||kind==='decision';
    only(b,['id','kind','title','caption','source','origin',...(graph?['nodes','edges']:['unit','decimals','columns','rows','total'])]);
    validText(title,'Figure title',160);validText(caption,'Takeaway',500);
    check(['illustrative','sourced','interpretation'].includes(origin),'Specify whether this is illustrative data, source data or editorial interpretation.');
    const raw=Number.isSafeInteger(source)&&source>0&&Object.hasOwn(sources,source)?sources[source]:source;
    const ref=evidence(raw);
    const uid='dk-'+(prefix?prefix+'-':'')+id;
    check(!/\{[{%]/.test(JSON.stringify(b)),'Liquid input is not allowed.');
    if(graph){
      check(Array.isArray(b.nodes)&&Array.isArray(b.edges),'Supply nodes and edges.');
      for(const n of b.nodes){check(plain(n),'Invalid node.');only(n,['id','label','note','owner']);}
      for(const e of b.edges){check(plain(e),'Invalid edge.');only(e,['from','to','label']);}
    }
    check(b.total===undefined||typeof b.total==='boolean','Use a boolean for the total row.');
    let difference='', visual=b;
    if(b.total){
      check(kind==='table'||kind==='bar','A total needs a table or a bar comparison.');
      check(Array.isArray(b.columns)&&Array.isArray(b.rows)&&b.rows.length>=1&&b.columns.length>1,'Add a heading and rows before summing.');
      const sums=b.columns.slice(1).map((col,i)=>{
        const scaled=b.rows.map(row=>{
          const n=row?.[i+1];
          check(Number.isFinite(n)&&Number.isSafeInteger(Math.round(n*1000))&&+n.toFixed(3)===n,'Totals require numeric entries with up to three decimal places.');
          return Math.round(n*1000);
        });
        let sum=0;
        for(const x of scaled){sum+=x;check(Number.isSafeInteger(sum),'Total is outside the supported range.')}
        return sum;
      });
      visual={...b,rows:[...b.rows,['Total',...sums.map(x=>x/1000)]]};
      if(sums.length===2){
        const delta=sums[1]-sums[0];
        check(Number.isSafeInteger(delta),'Difference is outside the supported range.');
        const val=(delta>0?'+':delta<0?'−':'')+(Math.abs(delta)/1000).toLocaleString('en-GB',{maximumFractionDigits:3});
        difference='<div class="dkv-difference"><span>'+esc(b.columns[2])+' − '+esc(b.columns[1])+'</span><strong>'+val+' '+esc(b.unit||'')+'</strong></div>';
      }
    }
    const picture=(graph?flow:measures)(visual,{uid,esc})+difference;
    const label={illustrative:'Illustrative example',sourced:'Source data',interpretation:'Editorial interpretation'}[origin];
    const html=`<figure class="dkv" id="${uid}" data-kind="${kind}" aria-labelledby="${uid}-heading">
  <figcaption><strong id="${uid}-heading">${esc(title)}</strong><span>${esc(caption)}</span></figcaption>
  ${picture}
  <div class="dkv-credit"><span>${label}</span><a href="${esc(ref.url)}" rel="external noopener" target="_blank">${esc(ref.title)} ↗</a><span>${esc(ref.release_scope)}</span></div>
</figure>`;
    check(!/\{[{%]/.test(html),'Generated output contains unexpected template markers.');
    return html;
  }

  // Quoted CSV plus Excel TSV and a compact pipe format. Never guess a missing cell.
  function records(text){
    check(typeof text==='string'&&text.length<=120000,'Input must fit in 120,000 characters.');
    text=text.replace(/^\ufeff/,'').replace(/\r\n?/g,'\n').replace(/\n+$/,'');
    check(text.trim(),'Add your data first.');
    const first=text.split('\n')[0].replace(/"(?:[^"]|"")*"/g,'');
    const sep=first.includes('\t')?'\t':first.includes('|')?'|':first.includes(';')?';':',';
    let rows=[],row=[],s='',quote=false,closed=false;
    function cell(){row.push(s.trim());s='';closed=false}
    for(let i=0;i<=text.length;i++){
      const c=i===text.length?'\n':text[i];
      if(quote){
        if(c==='"'&&text[i+1]==='"'){s+='"';i++}
        else if(c==='"'){quote=false;closed=true}
        else s+=c;
      }else if(c===sep){cell()}
      else if(c==='\n'){cell();if(row.some(Boolean))rows.push(row);row=[]}
      else if(c==='"'&&!s.trim()&&!closed){quote=true;s=''}
      else{check(!closed||/\s/.test(c),'Unexpected character after closing quote.');s+=c}
    }
    check(!quote,'Close the quoted value.');
    check(rows.length>0,'Add at least one row.');
    return rows;
  }
  const number=s=>/^[+-]?(?:0|[1-9]\d*)(?:\.\d+)?$/.test(s)&&Number.isFinite(Number(s))&&Math.abs(Number(s))<=Number.MAX_SAFE_INTEGER;
  function parse(kind,text){
    const rows=records(text);
    if(kind==='process'||kind==='decision'){
      // The studio stores node rows in parent-first order. Blank parent is the root.
      const header=rows.shift();
      const expected='id|label|owner|note|parent|branch';
      check(header.map(s=>s.toLowerCase()).join('|')===expected,'Keep this header: '+expected);
      const nodes=[],edges=[];
      for(const [i,r] of rows.entries()){
        check(r.length>=2&&r.length<=6,'Check diagram row '+(i+2)+'. Use up to six fields.');
        const [id,label,owner,note,parent,branch]=r;
        nodes.push({id,label,...(owner?{owner}:{}),...(note?{note}:{})});
        if(i===0)check(!parent&&!branch,'The first node is the root. Leave its parent and branch blank.');
        if(i>0){
          check(parent||kind==='process','Specify a parent for '+label+'.');
          edges.push({from:parent||nodes[i-1].id,to:id,...(branch?{label:branch}:{})});
        }
      }
      return {nodes,edges};
    }
    const columns=rows.shift();
    check(columns.length>=2,'Use one label column and at least one value column.');
    return {columns,rows:rows.map((r,i)=>{
      check(r.length===columns.length,'Row '+(i+2)+' has '+r.length+' cells. Expected '+columns.length+'.');
      return r.map((x,j)=>{
        check(x.trim(),'Empty cell at row '+(i+2)+', column '+(j+1)+'. Enter a value or remove the row.');
        if(!j)return x;
        if(kind==='table')return number(x)&&String(+x)===x?+x:x;
        check(number(x),'Row '+(i+2)+', column '+(j+1)+' needs a number. Use 12.5 without units or thousands separators.');
        return +x;
      });
    })};
  }
  function asText(b){
    const cell=x=>/["|;\r\n\t,]/.test(String(x))?'"'+String(x).replaceAll('"','""')+'"':String(x);
    const join=r=>r.map(cell).join(' | ');
    if(b.nodes){
      return ['id | label | owner | note | parent | branch',...b.nodes.map(n=>{
        const edge=b.edges.find(e=>e.to===n.id);
        return join([n.id,n.label,n.owner||'',n.note||'',edge?.from||'',edge?.label||'']);
      })].join('\n');
    }
    return [join(b.columns),...b.rows.map(join)].join('\n');
  }
  function standalone(b,css){
    const html=render(b);
    return `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'">
<title>${esc(b.title)}</title><style>body{max-width:900px;margin:clamp(12px,4vw,48px) auto;padding:0 14px}${css}</style></head><body><main>${html}</main></body></html>`;
  }
  return {render,parse,asText,standalone,esc,safeId,supported};
}
if(typeof module!=='undefined')module.exports=dkVisualKit(require('./measures'),require('./flow'));
