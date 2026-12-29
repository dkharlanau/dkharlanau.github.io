import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import reader from '../../scripts/article-engine/reader.js';
import visual from '../../scripts/article-engine/visual.js';
import model from '../../assets/js/article-engine.js';

const source={id:'EXAMPLE-1',title:'Public example',url:'https://example.org/',release_scope:'Example only'};
const article=JSON.parse(readFileSync(new URL('../../scripts/article-engine/pricing.json', import.meta.url)));
const sample={id:'comparison',kind:'bar',title:'Amounts',caption:'A signed example.',origin:'illustrative',
  unit:'EUR',columns:['Amount','First','Second'],rows:[['Net',2,4],['VAT',0.1,0.2]],source,total:true};

test('Studio rows and site rendering agree, including the signed total',()=>{
  const rows=visual.parse('bar','Amount\tFirst\tSecond\nNet\t2\t4\nVAT\t0.1\t0.2');
  assert.deepEqual(rows.rows,sample.rows);
  assert.match(visual.render({...sample,...rows}),/\+2.1 EUR/);
  assert.throws(()=>visual.parse('bar','Label|A\nOne|'));
  assert.throws(()=>visual.render({...sample,rows:[...sample.rows,['Total',2,4]]}));
  assert.throws(()=>visual.render({...sample,source:{...source,url:'javascript:alert(1)'}}));
  assert.throws(()=>visual.render({...sample,title:'{% include test %}'}));
});

test('other articles can use a static visual with no registered pricing model',()=>{
  const guide={id:'example',url:'/labs/example/',title:'Guide',subtitle:'Question',intro:'Answer',
    category:'Demo',owner:'Author',scope:'Local fixture',sources:{1:source},
    sections:[{id:'example-step',nav:'Value',title:'Compare',sources:[1],blocks:[['visual',{...sample,source:1}]]}]};
  const html=reader.render(guide);
  assert.match(html,/<table/);
  assert.doesNotMatch(html,/dk-trace|<script/);
  assert.throws(()=>reader.render({...guide,interactive:'unknown'}));
  guide.sections[0].blocks[0][1].source=2;
  assert.throws(()=>reader.render(guide),/Unbound/);
});

test('the written case matches the simulator at every plotted quantity',()=>{
  const blocks=article.sections.flatMap(s=>s.blocks).flatMap(b=>b[0]==='detail'?b[3]:[b]);
  const figure=id=>blocks.find(b=>b[0]==='visual'&&b[1].id===id)[1];
  const {base,simulate}=model.createPricing();
  const bill=(qty,copy)=>simulate({...base,qty,copy}).bill;
  const d=bill(10,'D'),b=bill(10,'B');
  assert.deepEqual(figure('price-components').rows,[['Net value',d.net/100,b.net/100],['VAT',d.tax/100,b.tax/100]]);
  for(const [label,order,invoice] of figure('volume-effect').rows){
    const qty=parseInt(label,10);
    assert.equal(bill(qty,'D').total,order*100);
    assert.equal(bill(qty,'B').total,invoice*100);
  }
});
