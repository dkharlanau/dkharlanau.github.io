// Shared by the static compiler and the browser. Only article_engine pages load this file.
(()=>{
'use strict';

// One synthetic sell-from-stock item. Vary inputs, then replay a fresh document chain.
// No connection to SAP. All money is in cents, prices per EA. Quantities are integers.
function createPricing() {
  const base = Object.freeze({
    qty:10, doc:'A', mapA:'ZSTD', mapB:'ZNET', ZSTD:'active', ZNET:'absent',
    keyOrder:'specific', general:true, specialPrice:100, generalPrice:120,
    end:6, discount:10, pgi:true, copy:'D', priceMonth:7, received:108000
  });
  const allowed = {
    doc:['A','B'], mapA:['ZSTD','ZNET'], mapB:['ZSTD','ZNET'],
    ZSTD:['active','stat','absent'], ZNET:['active','stat','absent'],
    keyOrder:['specific','generic'], general:[true,false], pgi:[true,false],
    end:[5,6,7], copy:['D','B'], priceMonth:[6,7]
  };
  const ranges = {qty:[1,30],specialPrice:[50,150],generalPrice:[50,150],discount:[0,30],received:[0,1000000]};
  function check(s) {
    if (!s || typeof s!=='object'||Object.keys(s).some(k=>!Object.hasOwn(base,k))) throw Error('Unknown input');
    for (const [k,values] of Object.entries(allowed)) if (!values.includes(s[k])) throw Error(k);
    for (const [k,[lo,hi]] of Object.entries(ranges)) if(!Number.isInteger(s[k])||s[k]<lo||s[k]>hi) throw Error(k);
  }
  function price(s,month) {
    // OVKK rows for 1010/10/00 + A or B + 1 are editable. Both procedures use ZPR0.
    // ZP01 is a synthetic access sequence. Every access is exclusive here.
    const ids = !s.general?['901']:s.keyOrder==='specific'?['901','902']:['902','901'];
    const trace = [];
    let source=null;
    for (const id of ids) {
      const state = source?'skipped':(id==='901'&&month>s.end)?'expired':'found';
      trace.push({id,state});
      if (state==='found') source=id;
    }
    if (!source) return {valid:false,reason:'ZPR0',month,source,trace};
    const mode = s[s['map'+s.doc]];
    const unit = 100*(source==='901'?s.specialPrice:s.generalPrice);
    const grossBase = s.qty*unit;
    const discountShown = mode==='absent'?null:Math.round(grossBase*s.discount/100);
    const saving = mode==='active'?discountShown:0;
    const net = grossBase-saving;
    // This fixture deliberately ignores the statistical discount in the tax base.
    const tax = Math.round(net*20/100);
    return {valid:true,trace,source,month,mode,unit,grossBase,discountShown,saving,net,tax,total:net+tax};
  }
  function simulate(s) {
    check(s);
    const order=price(s,6); // Pricing date 15 June.
    const delivered=order.valid&&s.pgi;
    const bill=!delivered?null:s.copy==='D'?{...order,copied:true,trace:[]}:price(s,s.priceMonth);
    const status = !order.valid?'order':!delivered?'pgi':!bill.valid?'invoice':'ok';
    const receivable = status==='ok'?bill.total:null;
    const difference = receivable===null?null:receivable-s.received;
    // Compare a fixed receipt with the simulated debit. No posting or clearing is performed.
    return {procedure:s['map'+s.doc],order,delivered,bill,status,receivable,difference};
  }
  return {base, simulate};
}

// Ordered evaluation is a presentation, not a graph. The caller supplies the
// observed evaluation order and explicit states from its bounded model.
function renderEvaluationPath(label,steps) {
  const states={found:'Found',expired:'Expired',skipped:'Skipped',disabled:'Disabled',copied:'Copied',waiting:'Not run'};
  const esc=value=>String(value).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
  if(typeof label!=='string'||!label.trim()||!Array.isArray(steps)||!steps.length||steps.length>12)throw Error('Invalid evaluation path');
  for(const step of steps)if(!step||typeof step.label!=='string'||!step.label.trim()||!Object.hasOwn(states,step.state)||typeof step.detail!=='string')throw Error('Invalid evaluation step');
  return `<div class="dk-evaluation"><h4>${esc(label)}</h4><ol>${steps.map(step=>`<li data-state="${step.state}"><div><strong>${esc(step.label)}</strong><span>${states[step.state]}</span></div><small>${esc(step.detail)}</small></li>`).join('')}</ol></div>`;
}

// This module is run at build time and again in the reader. All inputs are bounded.
function pricingTrace(api) {
  const base={...api.base,copy:'B'};
  const num=n=>n==null?'—':'€'+(n/100).toLocaleString('en-GB',{minimumFractionDigits:n%100?2:0,maximumFractionDigits:2});
  const fmtDate=m=>m===6?'15 Jun':'5 Jul';
  const validTo=m=>({5:'31 May',6:'30 Jun',7:'31 Jul'})[m];
  const sections={procedure:'OVKK',steps:'V/08',access:'V/07',records:'VK12',billing:'VTFL',account:'FI-AR'};
  const routes={procedure:'procedure-determination',steps:'anatomy',access:'access',records:'records',billing:'copy-repricing',account:'boundary'};
  const labels=['Procedure','Steps','Search','Records','Billing','Receipt'];
  function evaluationSteps(x,s){
    if(!x)return [{label:'Lookup',state:'waiting',detail:'No billing document in this replay.'}];
    if(x.copied)return [{label:x.source+' · Order record',state:'copied',detail:'D carries the order elements. No second lookup.'}];
    const steps=x.trace.map(t=>({label:t.id+(t.id==='901'?' · Customer + material':' · Material'),state:t.state,
      detail:t.state==='found'?num(x.unit)+' per EA selected':t.state==='expired'?'Valid until '+validTo(s.end):'Earlier exclusive access found a rate'}));
    if(!s.general)steps.push({label:'902 · Material',state:'disabled',detail:'Not in the configured search.'});
    return steps;
  }
  function traceCue(x,s){
    if(!x)return 'No invoice';
    if(x.copied)return 'D: copied '+x.source;
    return evaluationSteps(x,s).map(t=>t.label.split(' · ')[0]+' '+t.state).join(' → ');
  }
  function values(s){
    const r=api.simulate(s),o=r.order,b=r.bill;
    const gap=b?.valid?b.total-o.total:null;
    const signed=n=>n===0?'€0':(n>0?'+':'−')+num(Math.abs(n));
    const parts=gap===null?'':signed(b.net-o.net)+' net · '+signed(b.tax-o.tax)+' VAT';
    // Missing documents and a copied result are different explanations for
    // the absence of a second lookup. Follow the actual path for this item.
    const inspectAt=!o.valid?'records':!r.delivered||b?.copied?'billing':
      !b.valid||b.source!==o.source?'records':'access';
    const reasons=[];
    if(!o.valid) reasons.push('The order has no matching base price. This model stops before delivery.');
    else if(!r.delivered) reasons.push('Goods issue is pending. This example requires a full goods issue before billing.');
    else if(!b.valid) reasons.push('Order pricing succeeded. At billing the customer rate has expired and access 902 is off.');
    else if(b.copied) reasons.push('D carries the order elements into billing. There is no second search for a price.');
    else if(b.source!==o.source) reasons.push('On 5 July the customer rate has expired. The search moves from 901 to 902.'+(gap===0?' Both records have the same rate.':''));
    else if(o.source==='902'&&s.keyOrder==='generic')reasons.push('Both searches start with material. The successful exclusive access stops the lookup at 902.');
    else if(o.source==='902')reasons.push('The customer record expired before the order. Both searches find the material rate.');
    else reasons.push('The customer rate is valid on both pricing dates. A fresh lookup finds 901 again.');
    if(o.valid&&o.mode!=='active')reasons.push(o.mode==='absent'?'The procedure omits ZK01.':'ZK01 is statistical and leaves net unchanged here.');
    const line=(x)=>x?.valid?num(x.unit):x?'No rate':'—';
    const status=(x)=>x?.valid?x.copied?'Copied · D':x.source==='901'?'901 · customer':'902 · material':x?'No match':'Waiting';
    return {r,inspectAt,qty:s.qty+' × M-42',discount:!o.valid?'Price missing':o.mode==='absent'?'No discount':s.discount+'% '+(o.mode==='stat'?'statistical':'automatic discount'),proc:r.procedure,first:line(o),second:line(b),src1:status(o),src2:status(b),
      date2:!b?'No invoice':b.copied?'No lookup':fmtDate(s.priceMonth),net1:num(o.net),net2:num(b?.net),
      total1:num(o.total),total2:num(b?.total),change:gap==null?'Unavailable':signed(gap),parts,
      note:reasons.join(' '),fork:!!(o.valid&&b?.valid&&o.source!==b.source),gap,
      receipt:r.difference==null?'No invoice':r.difference===0?'Amounts match':num(Math.abs(r.difference))+(r.difference>0?' short':' over'),
      inspectorPath:!o.valid?'Order: '+traceCue(o,s)+' · Billing not run':'Order: '+o.source+' · '+(!b?'Billing not run':b.copied?'D: copied '+b.source:'B: '+traceCue(b,s)),
      inspectorDiscount:!o.valid?'No order calculation':(b?.valid?'Both: ':'Order: ')+(o.mode==='absent'?'ZK01 omitted':s.discount+'% ZK01 '+(o.mode==='stat'?'statistical':'active'))};
  }
  const output=(v,k)=>`<span data-out="${k}">${v[k]}</span>`;
  function markup(){
    const v=values(base),show=k=>output(v,k);
    const lane=i=>`<div class="dk-lane" data-lane="${i}">
      <div><small>${i===1?'Order pricing date':'Billing pricing lookup'}</small><strong>${i===1?'15 Jun':show('date2')}</strong></div>
      <div class="dk-source"><small>${show('src'+i)}</small><strong>${show(i===1?'first':'second')}<i> / ea</i></strong></div>
      <div><small>Net</small><strong>${show('net'+i)}</strong></div>
      <div><small>With VAT</small><strong>${show('total'+i)}</strong></div>
    </div>`;
    return `<section class="dk-trace" id="pricing-trace" aria-label="Illustrative order and invoice" data-split="yes" data-has-invoice="yes">
      <div class="dk-options"><div class="dk-spec"><b>One order item</b><span>C100</span> · ${show('qty')} · ${show('proc')} · ${show('discount')}</div>
        <div class="dk-tools" hidden data-js><div role="group" class="dk-switch" aria-label="Billing pricing type"><button type="button" data-copy="D" aria-pressed="false">D · Copy</button><button type="button" data-copy="B" aria-pressed="true">B · Reprice</button></div></div>
      </div>
      <div class="dk-comparison">
        <div class="dk-lanes">${lane(1)}${lane(2)}</div>
        <svg viewBox="0 0 46 140" preserveAspectRatio="none" aria-hidden="true" class="dk-fork"><path d="M0 35 H13 Q23 35 23 45 V95 Q23 105 33 105 H46 M23 65 V45 Q23 35 33 35 H46" fill="none" stroke="currentColor" stroke-width="1.8" vector-effect="non-scaling-stroke"/></svg>
        <div class="dk-delta"><small>Invoice minus order</small><strong>${show('change')}</strong><small>${show('parts')}</small></div>
      </div>
      <div class="dk-answer"><div aria-live="polite" aria-atomic="true">${show('note')}</div><button type="button" class="dk-action" data-js hidden data-toggle aria-expanded="false" aria-controls="dk-inspect">Inspect pricing ↓</button></div>
      <p class="dk-fine">Illustrative item · Full delivery · 20% VAT. Each change replays both documents from the chosen inputs; it does not edit an existing SAP order. Billing is dated 5 July; B uses a separately configurable pricing date. The guide below uses the starting values. <a href="#pricing-copy-repricing">Billing rules</a></p>
      <div id="dk-inspect" hidden>
        <div class="dk-inspector-summary">
          <div class="dk-summary-heading"><strong>Scenario replay</strong><button type="button" data-close-inspect aria-controls="dk-inspect">Close settings</button></div>
          <div class="dk-summary-result" role="status" aria-live="polite" aria-atomic="true">
            <div><span>Invoice minus order</span> <strong>${show('change')}</strong></div>
            <p>${show('inspectorPath')}</p>
            <p>${show('inspectorDiscount')}</p>
          </div>
        </div>
        <nav class="dk-tabs" aria-label="Inspect settings">${Object.keys(sections).map((k,i)=>`<button type="button" data-tab="${k}" aria-controls="dk-fields" aria-pressed="false">${sections[k]}<small>${labels[i]}</small></button>`).join('')}</nav>
        <div class="dk-panel"><div id="dk-fields"></div><div id="dk-results"></div></div>
        <div class="dk-actions"><a href="#pricing-access" data-explain>Read the rule ↓</a><button type="button" data-reset>Restore example</button></div>
      </div>
      <noscript><p>With D the invoice stays at €1,080. B starts a fresh lookup. The table below compares both outcomes.</p></noscript>
    </section>`;
  }
  function fields(k,s,v){
    const pick=(key,label,items,disabled=false)=>`<label>${label}<select data-key="${key}" ${disabled?'disabled':''}>${items.map(([x,y])=>`<option value="${x}" ${s[key]===x?'selected':''}>${y}</option>`).join('')}</select></label>`;
    const slide=(key,label,lo,hi,u='')=>`<label>${label} <output data-val="${key}">${s[key]}${u}</output><input type="range" aria-label="${label}" data-key="${key}" data-unit="${u}" min="${lo}" max="${hi}" step="1" value="${s[key]}"></label>`;
    const check=(key,label)=>`<label class="dk-check"><input data-key="${key}" type="checkbox" ${s[key]?'checked':''}>${label}</label>`;
    const h=t=>'<h3>'+t+'</h3>';
    if(k==='procedure')return h('Determine the procedure')+'<p>Sales area 1010 / 10 / 00 · C100 → 1</p>'+pick('doc','Order type → document indicator',[['A','OR → A'],['B','ZOR → B']])+pick('map'+s.doc,'OVKK · '+s.doc+' + 1',[['ZSTD','ZSTD'],['ZNET','ZNET']])+slide('qty','Order quantity',1,30,' ea');
    if(k==='steps')return h(v.proc+' · Procedure rows')+'<p>10 &nbsp; ZPR0 · Mandatory base price</p>'+pick(v.proc,'20 · ZK01 discount',[['active','Reduce net'],['stat','Statistical only'],['absent','Omit this step']])+slide('discount','ZK01 rate · % of step 10',0,30,'%')+'<p>30 &nbsp; MWST · 20% of net</p>';
    if(k==='access')return h('Find a base price')+(s.general?pick('keyOrder','First exclusive access',[['specific','901 · Customer + material'],['generic','902 · Material']]):'<p>Only 901 · Customer + material</p>')+check('general','Use material access 902')+'<p>Search stops after the first match. Check validity on each pricing date.</p>';
    if(k==='records')return h('Condition records')+slide('specialPrice','901 · C100 + M-42',50,150,' EUR')+pick('end','Customer rate valid through', [5,6,7].map(x=>[x,validTo(x)]))+slide('generalPrice','902 · M-42',50,150,' EUR')+slide('discount','ZK01 discount',0,30,'%');
    if(k==='billing')return h('Delivery → billing')+'<p>LF → F2 · Two alternative settings for this item</p>'+pick('copy','Pricing type',[['D','D · Copy elements'],['B','B · New pricing']])+pick('priceMonth','Pricing date for B',[[6,'15 June'],[7,'5 July']],s.copy==='D')+check('pgi','Post full goods issue');
    return h('Compare the receipt')+`<label>Receipt in EUR<input type="number" data-key="received" required step="0.01" min="0" max="10000" value="${s.received/100}"></label><p>Comparing amounts does not prove that a receivable has been cleared.</p>`;
  }
  function result(k,s,v){
    const {order:o,bill:b}=v.r;
    const val=(x,key)=>x?.valid?num(x[key]):'—';
    const rows=[['Base',val(o,'grossBase'),val(b,'grossBase')],['ZK01',...[o,b].map(x=>!x?.valid||x.mode==='absent'?'—':x.mode==='stat'?'Stat. '+num(x.discountShown):'−'+num(x.saving))],['Net',v.net1,v.net2],['VAT',val(o,'tax'),val(b,'tax')],['Total',v.total1,v.total2]];
    const search=k==='access'||k==='records'?`<section class="dk-evaluation-paths" data-stage-ref="PRC-STAGE-ACCESS PRC-STAGE-RECORD" aria-label="Ordered lookup evidence"><h3>Lookup replay</h3>${renderEvaluationPath('Order · 15 June',evaluationSteps(o,s))}${renderEvaluationPath(b?.copied?'Billing · D':b?'Billing pricing date · '+fmtDate(s.priceMonth):'Billing · not run',evaluationSteps(b,s))}<p>Read the <a href="#pricing-access">access rule and evidence</a>. Only the steps reached in this fixture are evaluated.</p></section>`:'';
    return `${search}<div class="table-scroll study-table study-table--compact" role="region" aria-label="Live pricing calculation" tabindex="0"><table class="study-table__table"><thead><tr><th scope="col">Item</th><th scope="col">Order</th><th scope="col">Invoice</th></tr></thead><tbody>${rows.map(([key,a,b])=>`<tr><th scope="row">${key}</th><td>${a}</td><td>${b}</td></tr>`).join('')}</tbody></table></div><p>Receipt ${num(s.received)} · <strong>${v.receipt}</strong></p>`;
  }
  function mount(root){
    let s={...base},current='access',opener=null;
    const q=t=>root.querySelector(t),each=(t,f)=>root.querySelectorAll(t).forEach(f);
    const chart=q('.dk-trace'),tray=q('#dk-inspect'),action=q('[data-toggle]');
    if(!chart||!tray||!action)return;
    const topLive=q('.dk-answer [aria-live]');
    // Keep the amount as text until the inspector can handle activation.
    const amount=q('.dk-delta strong');
    const explain=document.createElement('button');
    explain.type='button';
    explain.className='dk-why';
    explain.setAttribute('aria-controls','dk-inspect');
    explain.setAttribute('aria-expanded','false');
    amount.replaceWith(explain);
    explain.append(amount);
    function paint(rebuild=true){
      const v=values(s);
      each('[data-out]',e=>e.textContent=v[e.dataset.out]);
      chart.dataset.split=v.fork?'yes':'no';
      explain.dataset.inspect=v.inspectAt;
      explain.title='Trace this result in '+sections[v.inspectAt];
      explain.setAttribute('aria-label','Invoice minus order · '+v.change+'. '+explain.title);
      chart.dataset.hasInvoice=v.gap===null?'no':'yes';
      each('[data-copy]',e=>e.setAttribute('aria-pressed',String(e.dataset.copy===s.copy)));
      each('[data-tab]',e=>e.setAttribute('aria-pressed',String(e.dataset.tab===current)));
      if(rebuild)q('#dk-fields').innerHTML=fields(current,s,v);
      q('#dk-results').innerHTML=result(current,s,v);
      q('[data-explain]').setAttribute('href','#pricing-'+routes[current]);
    }
    function inspect(open,from=null){
      if(open&&tray.hidden)opener=from||action;
      tray.hidden=!open;action.setAttribute('aria-expanded',String(open));
      explain.setAttribute('aria-expanded',String(open));
      if(topLive)topLive.setAttribute('aria-live',open?'off':'polite');
      action.textContent=open?'Close settings ↑':'Inspect pricing ↓';
    }
    function openAt(t,key=current){
      current=key;inspect(true,t);paint();
      tray.scrollIntoView({block:'start'});
      q('[data-tab="'+key+'"]').focus({preventScroll:true});
    }
    function close(){
      inspect(false);
      const returnTo=opener?.isConnected?opener:action;
      opener=null;
      returnTo.scrollIntoView({block:'center'});
      returnTo.focus({preventScroll:true});
    }
    root.addEventListener('click',e=>{
      const t=e.target.closest('button');if(!t||!root.contains(t))return;
      if(t.hasAttribute('data-toggle')){if(tray.hidden)openAt(t);else close();return}
      if(t.hasAttribute('data-close-inspect')){close();return}
      if(t.dataset.copy){s.copy=t.dataset.copy;paint();return}
      if(t.hasAttribute('data-reset')){s={...base};paint();return}
      const key=t.dataset.tab||t.dataset.inspect;
      if(Object.hasOwn(sections,key)){
        if(t.dataset.inspect)openAt(t,key);
        else {current=key;inspect(true,t);paint()}
      }
    });
    function update(t,redraw){
      const key=t.dataset.key;if(!Object.hasOwn(base,key))return;
      if(!t.validity.valid){if(redraw&&key==='received')t.value=s.received/100;return}
      const val=typeof base[key]==='number'?Math.round(+t.value*(key==='received'?100:1)):typeof base[key]==='boolean'?t.checked:t.value;
      const next={...s,[key]:val};api.simulate(next);s=next;
      const out=q('[data-val="'+key+'"]');if(out)out.textContent=val+t.dataset.unit;
      paint(redraw);if(redraw)q('[data-key="'+key+'"]')?.focus({preventScroll:true});
    }
    root.addEventListener('input',e=>{if(['range','number'].includes(e.target.type))update(e.target,false)});
    root.addEventListener('change',e=>{if(e.target.tagName==='SELECT'||['checkbox','number'].includes(e.target.type))update(e.target,true)});
    root.addEventListener('keydown',e=>{if(e.key==='Escape'&&!tray.hidden){e.preventDefault();close()}});
    paint();each('[data-js]',e=>e.hidden=false);
  }
  return {base,markup,values,mount,fields,result,evaluationSteps};
}

// All key text, links and values already exist before this enhancement runs.
function startReader(root){
  if(!root)return;
  function reveal(){
    const target=document.getElementById(location.hash.slice(1));
    if(!target||!root.contains(target))return;
    if(target.closest('details')){
      for(let node=target;node&&node!==root;node=node.parentElement)if(node.tagName==='DETAILS')node.open=true;
      target.scrollIntoView({block:'start'});
    }
  }
  reveal();
  window.addEventListener('hashchange',reveal);
  root.addEventListener('click',e=>{
    const a=e.target.closest('a[href^="#"]');
    if(a){
      const target=document.getElementById(a.getAttribute('href').slice(1));
      if(target?.tagName==='DETAILS')target.open=true;
    }
  });
  if('IntersectionObserver' in window){
    const anchors=Array.from(root.querySelectorAll('.dk-toc a'));
    const spy=new IntersectionObserver(changes=>{
      for(const c of changes)if(c.isIntersecting){
        anchors.forEach(a=>{if(a.getAttribute('href')==='#'+c.target.id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});
      }
    },{rootMargin:'-12% 0px -62% 0px'});
    for(const a of anchors){const t=root.querySelector(a.getAttribute('href'));if(t)spy.observe(t)}
  }
  let closed=[];
  window.addEventListener('beforeprint',()=>{closed=Array.from(root.querySelectorAll('.dk-deep:not([open])'));closed.forEach(el=>el.open=true)});
  window.addEventListener('afterprint',()=>closed.forEach(el=>el.open=false));
  if(root.querySelector('.dk-trace'))pricingTrace(createPricing()).mount(root);
}
if(typeof module!=='undefined' && module.exports) module.exports={createPricing,pricingTrace,startReader,renderEvaluationPath};
else document.querySelectorAll('[data-dk-reader]').forEach(startReader);
})();
