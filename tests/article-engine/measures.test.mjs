import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
import dkMeasures from '../../scripts/article-engine/measures.js';

const helpers={uid:'dk-pricing-net',esc:t=>String(t).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')};
const data={id:'net', title:'Order and invoice', kind:'bar', columns:['Step','Order','Invoice'], rows:[['Base',1000,1200],['Net',900,1080]], unit:'EUR'};
const render = changes=>dkMeasures({...data,...changes},helpers);

test('table and chart use a common exact data source, including tiny values',()=>{
  const table=render({kind:'table'});
  assert.match(table,/study-table__table/);
  assert.match(table,/<th scope="row">Base<\/th>/);
  assert.match(table,/<th scope="col">Order<\/th>/);
  assert.ok(render().includes(table));
  assert.ok(render({kind:'line'}).includes(table));
  assert.match(render({rows:[['A',0.0034,0],['B',-1.04,2]],decimals:2}),/0\.0034 EUR/);
  assert.match(render({kind:'table',unit:'%',rows:[['A',5,'No rate']]}),/>5%<\/td>.*>No rate<\/td>/);
  assert.match(render({kind:'table',rows:[['A',-5,0]],unit:'€',decimals:2}),/−€5\.00/);
});

test('signed bars share zero and stay in the plot',()=>{
  const pos=render({rows:[['A',0,10],['B',2,5]]});
  assert.match(pos,/--dkv-zero:0%/);
  assert.match(pos,/left:0%;width:50%/);
  const mixed=render({rows:[['A',-10,30],['B',-5,10]]});
  assert.match(mixed,/--dkv-zero:25%/);
  assert.match(mixed,/left:0%;width:25%/);
  assert.match(mixed,/left:25%;width:75%/);
  assert.match(mixed,/left:12\.5%;width:12\.5%/);
  const neg=render({rows:[['A',-10,0],['B',-4,-5]]});
  assert.match(neg,/--dkv-zero:100%/);
  assert.match(neg,/left:60%;width:40%/);
  const zero=render({rows:[['A',0,0],['B',0,0]]});
  assert.equal((zero.match(/width:0%/g)||[]).length,4);
});

test('line points and tick labels remain finite and ordered, even for all-zero or all-negative input',()=>{
  for (const values of [[0,0,0],[-11,-10,-5],[15,10,-2],[1.3,1.6,1.9],[1e-7,3e-7,4e-7],[1e13,0,1e10]]) {
    const h=render({kind:'line',columns:['Date','Rate'],rows:values.map((n,i)=>['Day '+i,n])});
    assert.doesNotMatch(h,/NaN|Infinity|undefined/);
    const pts=h.match(/ points="([^"]+)"/)[1].split(' ').map(s=>s.split(',').map(Number));
    assert.deepEqual(pts.map(x=>x[0]),[0,50,100]);
    assert.ok(pts.every(([x,y])=>x>=0&&x<=100&&y>=0&&y<=100));
    assert.equal(Math.sign(pts[0][1]-pts[1][1]),Math.sign(values[1]-values[0]));
    assert.match(h,/View exact values/);
  }
});

test('strict typed inputs protect against ambiguous chart data and duplicate labels',()=>{
  for(const bad of [
    {rows:[['A',1,2]]},{rows:[['A','1',2],['B',1,2]]},
    {rows:[['A',1,2],[' a  ',3,4]]},{rows:[['A',1,2],['Ａ',3,4]]},
    {columns:['Key','A',' a']},{columns:['Key','A','B','C','D']},
    {rows:[['A',1,NaN],['B',2,0]]},{rows:[['A',1,2],['B',undefined,3]]},
    {rows:[['A',2,Infinity],['B',0,1]]},{rows:[['A',1],['B',0,1]]},
    {rows:Array.from({length:33},(_,i)=>[i,1,2])},{kind:'pie'},
    {decimals:-1},{decimals:2.2},{decimals:4},{unit:5},
    {kind:'table',rows:[['A',{},2]]},{kind:'table',rows:[['A','',2]]}
  ])assert.throws(()=>render(bad),/Measures/);
  assert.throws(()=>dkMeasures(data,{...helpers,uid:'" onclick="x'}),/safe/);
});

test('browser function is self-contained, deterministic and escapes attributes',()=>{
  const code=readFileSync(new URL('../../scripts/article-engine/measures.js',import.meta.url),'utf8');
  const fn=runInNewContext(code+';dkMeasures');
  const b={...data,kind:'line',title:'Title <strong>',columns:['k','x" style="color:red','B'],rows:[['<script>',0,10],['&',5,8]]};
  const out=fn(b,helpers);
  assert.equal(out,dkMeasures(b,helpers));
  assert.doesNotMatch(out,/<script>|<strong>|" style="color:red/);
  assert.match(out,/&lt;script&gt;/);
  assert.match(out,/&quot;/);
  assert.match(out,/aria-describedby="dk-pricing-net-numbers"/);
});
