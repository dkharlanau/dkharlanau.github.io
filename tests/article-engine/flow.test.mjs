import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import dkFlow from '../../scripts/article-engine/flow.js';

const helpers = {
  uid: 'dk-invoice-trace',
  esc: value => String(value).replaceAll('&','&amp;').replaceAll('<','&lt;')
    .replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;')
};
const view = b => dkFlow(b,helpers);
const clone = value => structuredClone(value);
const chain = {
  kind:'process', id:'trace', title:'Pricing path', caption:'Example',
  nodes:[
    {id:'order', label:'Order', owner:'Sales',note:'Quantity and date'},
    {id:'bill', label:'Invoice', owner:'Billing'},
    {id:'receipt', label:'Receipt'}
  ],
  edges:[{from:'order',to:'bill',label:'Copy control'},{from:'bill',to:'receipt'}]
};
const decision = {
  ...chain,kind:'decision',
  nodes:[
    {id:'mode',label:'Pricing type?'},
    {id:'copy',label:'Copy elements'},
    {id:'lookup',label:'Rate valid?'},
    {id:'specific',label:'Customer rate'},
    {id:'fallback',label:'Check material rate'}
  ],
  edges:[
    {from:'mode',to:'copy',label:'D'},
    {from:'mode',to:'lookup',label:'B'},
    {from:'lookup',to:'specific',label:'Yes'},
    {from:'lookup',to:'fallback',label:'No'}
  ]
};

test('an ordered process is static, script-free and independent of edge input order',()=>{
  const html = view(chain);
  assert.match(html,/<ol class="dkv-run"/);
  assert.match(html,/data-vwb-kind="process"/);
  assert.match(html,/Sales/);
  assert.match(html,/Quantity and date/);
  assert.match(html,/Copy control/);
  assert.doesNotMatch(html,/<script|<style|style=|onclick=/);
  assert.deepEqual(Array.from(html.matchAll(/data-node="([^"]*)"/g), m=>m[1]),['order','bill','receipt']);
  const reversed = clone(chain);
  reversed.edges.reverse();
  assert.equal(view(reversed),html);
  assert.equal(reversed.edges[0].from,'bill');
});
test('a native nested decision exposes every route and preserves sibling order',()=>{
  const html = view(decision);
  assert.match(html,/data-vwb-kind="checkpoint-flow"/);
  assert.equal((html.match(/<ul /g)||[]).length,2);
  assert.equal((html.match(/class="dkv-fork-edge"/g)||[]).length,4);
  assert.ok(html.indexOf('>D<')<html.indexOf('>B<'));
  assert.ok(html.indexOf('>Yes<')<html.indexOf('>No<'));
  assert.match(html,/data-split="2"/);
  const rotated = clone(decision);
  rotated.edges.reverse();
  assert.equal(view(rotated),html);
});
test('structural errors are explicit and do not render a misleading graph',()=>{
  for(const [base,edit,error] of [
    [chain,b=>b.nodes[1].id='order',/Duplicate node/],
    [chain,b=>b.nodes[1].label='   ',/nonempty/],
    [chain,b=>b.nodes[1].owner=0,/text/],
    [chain,b=>b.nodes[1].note='A'.repeat(501),/500/],
    [chain,b=>b.nodes[1].label='a\u0001b',/control/],
    [chain,b=>b.nodes[1].id='id" onclick="x',/ID/],
    [chain,b=>b.nodes[0].untrusted='string',/unsupported field/],
    [chain,b=>b.edges[1].to='missing',/unknown target/],
    [chain,b=>b.edges[1].from='missing',/unknown source/],
    [chain,b=>b.edges[1].from='receipt',/loops/],
    [chain,b=>b.edges.push({from:'receipt',to:'order'}),/cycles/],
    [chain,b=>b.edges.push(b.edges[0]),/Duplicate edge/],
    [chain,b=>b.edges.splice(0,1),/Disconnected/],
    [chain,b=>b.edges[1].from='order',/consecutive/],
    [chain,b=>b.kind='decision',/fork/],
    [decision,b=>b.edges[1].label=' d ',/Duplicate branch/],
    [decision,b=>b.edges[1].label='Ｄ',/Duplicate branch/],
    [decision,b=>b.edges.push({from:'copy',to:'fallback',label:'Maybe'}),/multiple parents/],
    [decision,b=>delete b.edges[0].label,/Label every branch/],
    [decision,b=>b.nodes.length=25,/3–24/],
    [decision,b=>b.edges.push(null),/must be an object/]
  ]){
    const copy=clone(base);
    edit(copy);
    assert.throws(()=>view(copy),error);
  }
});
test('long notes use native disclosure and escape markup, including template input',()=>{
  const copy=clone(decision);
  copy.nodes[0].label='<img src=x onerror=alert(0)>';
  copy.nodes[0].note='{{ page.title }}'+'<script>abc</script>'.repeat(5);
  copy.edges[0].label='<script>abc</script>';
  const html=view(copy);
  assert.match(html,/<details class="dkv-flow-more"><summary>/);
  assert.match(html,/&lt;script&gt;/);
  assert.doesNotMatch(html,/<script|<img|\{\{/);
});
test('at eight edges a tall decision remains a single column, deeper branches require splitting',()=>{
  const d=clone(decision);
  for(let i=0;i<7;i++){
    const from=d.nodes.at(-1).id;
    const to='point-'+i;
    d.nodes.push({id:to,label:'Next '+i});
    d.edges.push({from,to});
    if(i===5)assert.doesNotMatch(view(d),/data-split="[23]"/);
  }
  assert.throws(()=>view(d),/eight edges/);
});
test('browser global and CommonJS entry points agree without additional runtime code',()=>{
  const source=readFileSync(new URL('../../scripts/article-engine/flow.js',import.meta.url),'utf8');
  const html=runInNewContext(source+';dkFlow(input,helpers)',{input:decision,helpers});
  assert.equal(html,view(decision));
});
