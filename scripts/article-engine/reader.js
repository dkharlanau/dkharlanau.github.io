// Static first. Only an explicitly registered simulator can add controls.
const {createPricing, pricingTrace}=require('../../assets/js/article-engine.js');
const visuals=require('./visual.js');
const escape=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
function safeURL(url){
  if(typeof url!=='string'||/[\s\\<>"{}]/.test(url))throw Error('Unsafe link '+url);
  if(!/^(\/(?!\/)|#[\w-]+$|https:\/\/)/.test(url))throw Error('Use https, an anchor or a site path');
  return escape(url);
}
function txt(s){
  if(typeof s!=='string'||!s.trim())throw Error('Supply text');
  const tag=/\[(.+?)\]\(([^)]+)\)|\*\*(.+?)\*\*/g;
  let last=0,html='';
  for(const m of s.matchAll(tag)){
    html+=escape(s.slice(last,m.index))+(m[3]?'<strong>'+escape(m[3])+'</strong>':'<a href="'+safeURL(m[2])+'">'+escape(m[1])+'</a>');
    last=m.index+m[0].length;
  }
  return html+escape(s.slice(last));
}
function render(d){
  if(/\{[%{]/.test(JSON.stringify(d)))throw Error('Liquid syntax is not accepted');
  if(d.segment){
    if(d.segment!=='sales-order'||d.id!==d.segment||d.interactive)throw Error('Unregistered segment');
    return require('./order')(d,escape,safeURL);
  }
  const prefix=d.id, used=new Set();
  const id=k=>{if(!/^[a-z][a-z0-9-]+$/.test(k)||used.has(k))throw Error('Bad or repeated id '+k);used.add(k);return k};
  if(!/^[a-z][a-z0-9-]*$/.test(prefix)||!d.sections?.length||!/^\/(?!\/)[a-z0-9/-]+\/$/.test(d.url))throw Error('Article needs id, route and sections');
  if(d.interactive&&d.interactive!=='pricing')throw Error('Unregistered model');
  const pricing=d.interactive==='pricing';
  if(pricing&&d.id!=='pricing')throw Error('Pricing adapter requires its own source');
  if(pricing){
    const expected=['CONTEXT','PROCEDURE','CONDITION','ACCESS','RECORD','CALCULATION','COMPETE','RESULT'];
    if(d.stages?.length!==expected.length||d.stages.some((x,i)=>x.order!==i+1||x.id!=='PRC-STAGE-'+expected[i]))throw Error('Check stage IDs against the pricing pipeline');
    used.add('pricing-trace');
  }
  const list=(rows,tag='ul')=>'<'+tag+'>'+rows.map(x=>'<li>'+txt(x)+'</li>').join('')+'</'+tag+'>';
  const block=b=>{
    const [type,x,y,z]=b;
    switch(type){
      case 'visual':
        if(!Number.isSafeInteger(x?.source)||!Object.hasOwn(d.sources,x.source))throw Error('Article visual needs a numbered reference in the article registry');
        return visuals.render(x,d.sources,d.id);
      case 'p':return '<p>'+txt(x)+'</p>';
      case 'note':return '<p class="dk-note">'+txt(x)+'</p>';
      case 'h':return `<h3 id="${id(x)}">${txt(y)}</h3>`;
      case 'steps':return list(x,'ol');
      case 'list':return list(x);
      case 'detail':return `<details class="dk-deep" id="${id(x)}"><summary>${txt(y)}</summary>${z.map(block).join('\n')}</details>`;
      case 'open':if(!pricing||!['procedure','access','steps','billing','account','records'].includes(x))throw Error('Invalid inspector target');
        return `<button type="button" data-js hidden data-inspect="${x}" class="dk-inline">${txt(y)} ↑</button>`;
      case 'table':
        if(!Array.isArray(y)||y.length<2||!z.length||z.some(r=>r.length!==y.length))throw Error('Invalid table '+x);
        return `<div class="table-scroll study-table study-table--compact" tabindex="0" role="region" aria-label="${escape(x)}"><table class="study-table__table"><caption>${txt(x)}</caption><thead><tr>${y.map(c=>'<th scope="col">'+txt(c)+'</th>').join('')}</tr></thead><tbody>${z.map(row=>'<tr><th scope="row">'+txt(row[0])+'</th>'+row.slice(1).map(c=>'<td>'+txt(c)+'</td>').join('')+'</tr>').join('\n')}</tbody></table></div>`;
      default:throw Error('Unknown block type '+type);
    }
  };
  const keys=Object.keys(d.sources);
  const source=k=>{
    const item=d.sources[k];
    if(!item?.title||!item.release_scope||!item.id||!item.url?.startsWith('https://'))throw Error('Missing source '+k);
    if(pricing&&!['help.sap.com','learning.sap.com','userapps.support.sap.com'].includes(new URL(item.url).hostname))throw Error('Review SAP source host');
    return `<a href="${safeURL(item.url)}" rel="external noopener" target="_blank">${escape(item.title)} ↗</a>`;
  };
  const section=(s,i)=>{
    if(!s.sources?.length||!s.blocks.length||!s.nav)throw Error('Missing evidence, text or navigation for '+s.id);
    const refs=s.sources.map(n=>source(n));
    const checkBindings=items=>items.forEach(row=>{
      if(row[0]==='detail')checkBindings(row[3]);
      else if(row[0]==='visual'&&!s.sources.includes(row[1].source))throw Error('Unbound visual reference in '+s.id);
    });
    checkBindings(s.blocks);
    const stageIds=(s.stageOrders||[]).map(x=>{
      if(!Number.isInteger(x)||!d.stages?.[x-1])throw Error('Unknown stage');
      return d.stages[x-1].id;
    });
    const association=stageIds.length?' data-stages="'+escape(stageIds.join(' '))+'"':'';
    return `<section class="dk-section" id="${id(s.id)}"${association}>
<header class="research-canvas__intro"><div class="dk-chapter">${String(i+1).padStart(2,'0')} / ${escape(s.nav)}</div><h2>${txt(s.title)}</h2></header>
${s.blocks.map(block).join('\n')}
<div class="dk-ref">${refs[0]}${refs.length>1?'<details><summary>More sources ('+(refs.length-1)+')</summary>'+refs.slice(1).join(' ')+'</details>':''}</div>
</section>`;
  };
  const reading=`<div class="dk-body">
<nav class="dk-toc" aria-label="In this article"><strong>In this article</strong>
${pricing?'<a href="#pricing-trace">Working example</a>':''}
${d.sections.map(({id,nav},i)=>`<a href="#${id}"><span>${String(i+1).padStart(2,'0')}</span>${escape(nav)}</a>`).join('\n')}
<a href="#${prefix}-sources">Sources</a></nav>
<div class="dk-reading">${d.sections.map(section).join('\n')}
<section class="dk-section" id="${id(prefix+'-sources')}"><h2>Sources and scope</h2>
<p>${txt(d.scope)}</p>
<details class="dk-deep"><summary>Source index · ${keys.length} references</summary>
<ol class="dk-register">${keys.map(n=>`<li>${source(n)}<small>${escape(d.sources[n].release_scope)}</small></li>`).join('\n')}</ol>
</details>
${(d.datasets||[]).length?'<details class="dk-deep"><summary>Research data and configuration</summary><ul>'+d.datasets.map(([name,file])=>'<li><a href="'+safeURL('/labs/enterprise-context/data/'+file+'.json')+'">'+escape(name)+'</a></li>').join('')+'</ul></details>':''}
${d.links?.length?'<h3>Follow the document</h3><div class="research-route-list">'+d.links.map(([label,why,path])=>`<a href="${safeURL('/labs/enterprise-context/'+path)}"><strong>${escape(label)}</strong><small>${escape(why)}</small></a>`).join('')+'</div>':''}
</section>
<p class="dk-fine"><a href="{{ page.ai_sidecar | relative_url }}">Machine-readable article</a></p>
<a class="dk-return" href="#${prefix}-start">↑ Back to the start</a>
</div></div>`;
  const trace=pricing?pricingTrace(createPricing()).markup():'';
  const html=`<article data-dk-reader id="${id(prefix+'-start')}">
    <header class="dk-intro lab-intro">
      <div class="dk-by">${escape(d.category)} · Field guide · <time datetime="{{ page.last_reviewed | date: '%F' }}">{{ page.last_reviewed | date: '%d %b %Y' }}</time></div>
      <h1>${escape(d.title)}</h1><p class="dk-lead">${txt(d.subtitle)}</p>
      <div class="dk-by"><a href="/about/" rel="author" id="article-author-name">${escape(d.owner)}</a> · <a href="#${prefix}-sources">Sources and scope</a>${pricing?' · <a href="#pricing-faq">Diagnose a price</a>':''}</div>
    </header>
    ${trace}
    <p class="dk-take">${txt(d.intro)}</p>
    ${reading}
  </article>`;
  for(const match of html.matchAll(/href="#([^"]+)"/g))if(!html.includes('id="'+match[1]+'"'))throw Error('Dangling anchor '+match[1]);
  const all=[...html.matchAll(/\sid="([^"]+)"/g)].map(m=>m[1]);
  if(new Set(all).size!==all.length)throw Error('Repeated element id');
  return html.replace(/^ +$/gm,"");
}
module.exports={render,escape};


if(require.main===module){
  const article=JSON.parse(require('node:fs').readFileSync(0,'utf8'));
  process.stdout.write(render(article));
}
