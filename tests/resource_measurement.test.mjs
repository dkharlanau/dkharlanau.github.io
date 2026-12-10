import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import {readFileSync} from 'node:fs';

test('events require an explicit choice and never include form values', () => {
  const events = [], listeners = {}, control = {checked:false, addEventListener:(n,f)=>listeners[n]=f};
  const doc = {querySelector:()=>control, addEventListener:(n,f)=>listeners[n]=f, getElementById:()=>null};
  const store = {getItem:()=>null, setItem:()=>{}};
  vm.runInNewContext(readFileSync('assets/resource-measurement.js','utf8'), {document:doc, localStorage:store, location:{pathname:'/atlas/diagnostics/'}, window:{gtag:(...a)=>events.push(a)}});
  const target = {matches:s=>s.includes('/atlas/diagnostics/'),closest:()=>target};
  listeners.click({target}); assert.equal(events.length,0);
  control.checked=true; listeners.change(); listeners.click({target});
  assert.equal(events.length,1); assert.equal(events[0][2].resource_action,'open_diagnostic');
  assert.deepEqual(Object.keys(events[0][2]).sort(), ['resource_action','resource_path']);
  control.checked=false; listeners.change(); listeners.click({target}); assert.equal(events.length,1);
});
