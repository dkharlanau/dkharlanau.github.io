import {test} from 'node:test';
import assert from 'node:assert/strict';
import api from "../../assets/js/article-engine.js";
const {base,simulate}=api.createPricing();
const run=(s={})=>simulate({...base,...s});
test('baseline reconciles one full invoice with the fixed receipt',()=>{
 const r=run();assert.deepEqual([r.order.unit,r.order.saving,r.order.net,r.order.tax,r.receivable,r.difference],[10000,10000,90000,18000,108000,0])
});
test('D copies the elements at the same quantity, B looks up rates using the supplied date',()=>{
 const d=run(),b=run({copy:'B'}),early=run({copy:'B',priceMonth:6});
 assert.equal(d.bill.copied,true);assert.equal(d.bill.trace.length,0);
 assert.equal(b.order.total,d.order.total);assert.equal(b.bill.source,'902');assert.equal(b.receivable,129600);assert.equal(b.difference,21600);
 assert.equal(early.receivable,108000);assert.equal(run({copy:'B',end:7}).difference,0)
});
test('the active OVKK row determines whether condition records matter',()=>{
 assert.equal(run({doc:'B'}).order.mode,'absent');assert.equal(run({doc:'B'}).receivable,120000);
 assert.equal(run({doc:'B',mapB:'ZSTD'}).receivable,108000);
 assert.equal(run({mapA:'ZNET',discount:29}).receivable,120000);
 assert.equal(run({mapA:'ZNET',ZNET:'active',discount:20}).receivable,96000)
});
test('active, statistical and missing are distinct',()=>{
 assert.equal(run({discount:20}).difference,-12000);assert.equal(run({ZSTD:'stat'}).order.discountShown,10000);
 assert.equal(run({ZSTD:'absent'}).order.discountShown,null);assert.equal(run({ZSTD:'stat'}).receivable,120000)
});
test('exclusive access stops after a match, including when the general record comes first',()=>{
 const r=run({keyOrder:'generic'});assert.equal(r.order.source,'902');
 assert.equal(r.order.trace[1].state,'skipped');assert.equal(run({end:5}).order.trace[0].state,'expired');
 assert.equal(run({end:5}).order.source,'902');assert.equal(run({generalPrice:51}).receivable,108000)
});
test('missing order price stops delivery, missing invoice price preserves order',()=>{
 let r=run({end:5,general:false});assert.equal(r.status,'order');assert.equal(r.delivered,false);assert.equal(r.bill,null);
 r=run({copy:'B',general:false});assert.equal(r.status,'invoice');assert.equal(r.order.total,108000);assert.equal(r.difference,null);
 assert.equal(run({general:false,copy:'D'}).status,'ok')
});
test('no PGI means no invoice in this fixture and a receipt does not force one',()=>{
 const r=run({pgi:false});assert.equal(r.receivable,null);assert.equal(r.difference,null);assert.equal(r.order.total,108000);
 assert.equal(run({received:200000}).difference,-92000)
});
test('reject unknown fields, invalid controls and unsupported assumptions',()=>{
 for(const bad of [{currency:'GBP'},{doc:'Q'},{qty:1.5},{qty:0},{end:13},{copy:'F'},{discount:-5},{discount:Infinity},{received:2.2},{pgi:1}])assert.throws(()=>run(bad))
});
test('synthetic price matrix: all 8,640 paths preserve amounts and stops',()=>{
 let count=0;
 for(const doc of ['A','B'])for(const mode of ['absent','active','stat'])for(const general of [true,false])for(const keyOrder of ['specific','generic'])for(const end of [5,6,7])for(const pgi of [true,false])for(const copy of ['B','D'])for(const priceMonth of [6,7])for(const qty of [1,7,30])for(const discount of [0,1,9,17,30]){
 const r=run({doc,ZSTD:mode,ZNET:mode,general,keyOrder,end,pgi,copy,priceMonth,qty,discount,specialPrice:101,generalPrice:123});
 for(const a of [r.order,r.bill])if(a?.valid){
 assert.equal(a.total,a.net+a.tax);assert.equal(a.grossBase,a.net+a.saving);assert.equal(a.unit*qty,a.grossBase);
 assert.ok(Number.isSafeInteger(a.total));assert.ok(a.saving>=0&&a.saving<=a.grossBase)
 }
 if(!pgi||!r.order.valid)assert.equal(r.bill,null);
 if(r.status!=='ok')assert.equal(r.receivable,null);
 else {assert.equal(r.difference,r.receivable-base.received);if(copy==='D')assert.equal(r.bill.total,r.order.total)}
 count++
 }
 assert.equal(count,8640);
})

test('net and VAT changes reconcile in both directions, including missing invoices',()=>{
  const trace=api.pricingTrace(api.createPricing());
  const values=patch=>trace.values({...trace.base,...patch});
  assert.equal(values({}).parts,'+€180 net · +€36 VAT');
  assert.equal(values({generalPrice:80}).parts,'−€180 net · −€36 VAT');
  assert.equal(values({end:7}).change,'€0');
  assert.equal(values({copy:'D'}).src2,'Copied · D');
  assert.equal(values({general:false}).parts,'');
  assert.equal(values({general:false}).change,'Unavailable');
  assert.equal(values({generalPrice:100}).fork,true);
});

test('the amount leads to the setting that explains the current outcome',()=>{
  const trace=api.pricingTrace(api.createPricing());
  const destination=patch=>trace.values({...trace.base,...patch}).inspectAt;
  assert.equal(destination({}),'records');
  assert.equal(destination({end:7}),'access');
  assert.equal(destination({copy:'D'}),'billing');
  assert.equal(destination({general:false}),'records');
  assert.equal(destination({pgi:false}),'billing');
  assert.equal(destination({end:5,general:false}),'records');
});
