// A bounded projection of the Enterprise Context graph. No SAP rules run here.
const {renderEvaluationPath}=require('../../assets/js/article-engine.js');

function evidence(d,esc,url) {
  const refs=Object.keys(d.sources);
  const links=Object.entries(d.bindings).map(([id,ids])=>{
    const numbers=ids.map(key=>{
      const n=refs.indexOf(key)+1;
      if(!n)throw Error('Unbound evidence '+key);
      return `<a href="#order-source-${n}" aria-label="Source ${n} for ${esc(id)}">${n}</a>`;
    });
    return `<li>${esc(id)} · ${numbers.join(', ')}</li>`;
  });
  return `<details class="dk-provenance">
    <summary>Graph relationships and SAP sources</summary>
    <p>Synthetic case ${esc(d.case.id)} · ${esc(d.graph)} · Graph status: ${esc(d.status)}. These are model relationships. The shipping point also appears in the scheduling inputs, separately from the explicit edges below.</p>
    <ul>${d.edges.map(e=>`<li><code>${esc(e.from)}</code> <strong>${esc(e.predicate)}</strong> <code>${esc(e.to)}</code></li>`).join('\n')}</ul>
    <h3>Sources by determination</h3>
    <ul>${links.join('\n')}</ul>
    <ol>${refs.map((key,i)=>{
      const s=d.sources[key];
      return `<li id="order-source-${i+1}"><a href="${url(s.url)}">${esc(s.title)}</a> · ${esc(s.id)}<br>${esc(s.release_scope)} · on-premise · Register check ${esc(s.verified_at)}</li>`;
    }).join('\n')}</ol>
  </details>`;
}

// The labels and reading order carry the full relationship even without SVG.
const marks={
  plant:'M3 28V12l8 5v-6l8 5V5h6l2 23H3ZM8 22h2m4 0h2m4 0h2',
  point:'M3 28V11l13-7 13 7v17H3ZM9 28V14h14v14M9 19h14M9 23h14',
  route:'M9 7h13a5 5 0 0 1 0 10H10a4 4 0 0 0 0 8h13M9 7a3 3 0 1 1-6 0 3 3 0 1 1 6 0M29 25a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
  date:'M5 7h22v20H5zM5 13h22M11 4v6m10-6v6M10 18h2m3 0h2m3 0h2m-12 4h2m3 0h2',
  atp:'M4 10l12-6 12 6v13l-12 6-12-6zm0 0 12 6 12-6M16 16v13M10 7l12 6'
};
function node(mark,title,hint){
  return `<li><svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${marks[mark]}"/></svg>
    <span><strong>${title}</strong><small>${hint}</small></span></li>`;
}
function order(d,esc,url) {
  const {plant,default:other,confirmed,requested,id}=d.case;
  if(![requested,confirmed].every(Number.isSafeInteger)||!(requested>confirmed&&confirmed>0)
     ||!plant||!other||plant===other||d.priority.length!==3||d.checks.length!==3)
    throw Error('Incomplete order example');
  const [first,second,last]=d.priority.map(x=>x[0].toUpperCase()+x.slice(1));
  const lookup=renderEvaluationPath('Master data · Stop at the first match',[
    {label:first,state:'found',detail:plant},
    {label:second,state:'skipped',detail:'Unspecified'},
    {label:last,state:'skipped',detail:other}
  ]);
  const change=(a,b)=>`<span class="dk-proposed">${esc(a)}</span><span class="dk-explicit">${esc(b)}</span>`;
  return `<div data-dk-reader class="dk-order" data-case="${esc(id)}">
    <fieldset><legend>Compare plant sources</legend>
      <label><input type="radio" name="order-plant" value="proposal" checked><span>Proposed <span>${esc(plant)}</span></span></label>
      <label><input type="radio" name="order-plant" value="explicit"><span>Explicit <span>${esc(other)}</span></span></label>
    </fieldset>
    <div class="dk-comparison">
      <div class="dk-origin">
        <h3>Where the plant came from</h3>
        <div class="dk-proposed">${lookup}</div>
        <div class="dk-explicit">
          <h4>Hypothesis · Accepted item value</h4>
          <p>Suppose a user or an inbound message supplied ${esc(other)}. Compare the item with the original entry or payload. A matching material default cannot establish the source.</p>
        </div>
      </div>
      <div class="dk-balance" aria-live="polite" aria-atomic="true">
        <h3>Confirmed quantity</h3>
        <div class="dk-proposed">
          <div class="dk-amount"><strong>${confirmed}</strong> of ${requested} <span>at ${esc(plant)}</span></div>
          <div class="dk-units" aria-hidden="true"><svg width="100%" height="16" viewBox="0 0 ${requested} 16" preserveAspectRatio="none"><rect width="${confirmed}" height="16" fill="currentColor"/></svg></div>
          <p>${requested-confirmed} units remain unconfirmed. No later date is given.</p>
        </div>
        <div class="dk-explicit">
          <strong>Re-evaluation required</strong>
          <p>The example supplies no shipping point, route, schedule or ATP result for ${esc(other)}.</p>
        </div>
      </div>
    </div>
    <figure class="dk-branch">
      <figcaption><h3>Two paths into ATP</h3>
        <p>The plant sets the location for the supply check. Shipping and scheduling determine when the material must be ready.</p>
      </figcaption>
      <div class="dk-route">
        <div class="dk-direct"><span>Supply at the item plant</span></div>
        <ol aria-label="How the plant influences the date used by ATP">
          ${node('plant',change(plant,other),'Item plant')}
          ${node('point','Shipping point','Departure')}
          ${node('route','Route','Transit time')}
          ${node('date','Scheduling','Availability date')}
          ${node('atp','ATP',change(confirmed+' units','Recheck'))}
        </ol>
      </div>
      <p class="dk-proposed"><strong>What to check first.</strong> The shipping point is valid for ${esc(plant)} and the loading group. The route is unexpected. The ship-to and sold-to zones differ. Verify the destination before changing configuration.</p>
      <p class="dk-explicit"><strong>What changes.</strong> Recheck the point and route, recalculate the material availability date and run ATP for ${esc(other)}. The cause of a shortfall cannot be read from a plant code.</p>
    </figure>
    <details><summary>Inspect the settings and master data</summary>
      <p>Check for an explicit item value before tracing the classic defaults. An override is separate from master-data priority. Check any later aATP substitution independently.</p>
      <ol>${d.checks.map(([title,cue])=>`<li><strong>${esc(title)}.</strong> ${esc(cue)}</li>`).join('\n')}
        <li><strong>Availability.</strong> ${esc(d.scopeCheck)} Read the confirmation on the schedule line. Physical delivery is a separate event.</li>
      </ol>
      <p>These relationships show dependencies. The execution sequence can vary.</p>
    </details>
    <details><summary>Explain the decision in an interview</summary>
      <p class="dk-proposed">“The customer-material record explains ${esc(plant)}. ATP confirmed ${confirmed} of ${requested} there. ${esc(d.diagnosis)}”</p>
      <p class="dk-explicit">“I would prove where the explicit plant came from, validate the new shipping inputs and recalculate the dates. I need a fresh confirmation before promising a quantity.”</p>
    </details>
    ${evidence(d,esc,url)}
  </div>`;
}
module.exports=order;
