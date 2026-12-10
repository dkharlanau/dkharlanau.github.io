import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';

function calculator() {
  const values = {years:1, volume:12000, manualMinutes:4, hourly:30, setup:6000, annual:3000, usageUnit:0, exceptionRate:10, exceptionMinutes:5};
  const inputs = Object.fromEntries(Object.entries(values).map(([key, value]) => [key, {value, get valueAsNumber() {return Number(this.value);}}]));
  const output = Object.fromEntries(['period','manual','automated','difference','breakEven','exceptionThreshold'].map(key => [key, {textContent:''}]));
  const handlers = {};
  const buttons = {};
  const form = {elements:{namedItem:name=>inputs[name]}, reportValidity:()=>true, addEventListener:(name,fn)=>handlers[name]=fn, querySelector:selector=>({addEventListener:(_,fn)=>buttons[selector]=fn}), hidden:true};
  const results = {querySelector:selector=>output[selector.match(/"(.*?)"/)[1]]};
  const document = {getElementById:id=>id==='ams-cost-inputs'?form:results};
  vm.runInNewContext(readFileSync('assets/sap-ams-cost-estimate.js','utf8'), {document, Intl, BigInt, location:{hash:''}});
  return {inputs,output,calculate:()=>handlers.submit({preventDefault(){}}), load:()=>buttons['[data-load-queue-example]']()};
}

test('queue example reproduces the published results and review threshold', () => {
  const c=calculator(); c.load();
  assert.match(c.output.manual.textContent, /\$14,400\.00/);
  assert.match(c.output.automated.textContent, /\$11,700\.00/);
  assert.match(c.output.breakEven.textContent, /1,680/);
  assert.match(c.output.exceptionThreshold.textContent, /39\.06%/);
  c.inputs.exceptionRate.value=50; c.calculate();
  assert.match(c.output.automated.textContent, /\$16,500\.00/);
  assert.match(c.output.difference.textContent, /\$2,100\.00 higher/);
});

test('threshold correctly handles zero review labor and costs outside the range', () => {
  const c=calculator(); c.load(); c.inputs.exceptionMinutes.value=0; c.calculate();
  assert.match(c.output.exceptionThreshold.textContent, /No threshold/);
  c.inputs.exceptionMinutes.value=8; c.inputs.setup.value=50000; c.calculate();
  assert.match(c.output.exceptionThreshold.textContent, /more even with no/);
  c.inputs.setup.value=0; c.inputs.annual.value=0; c.inputs.usageUnit.value=0; c.inputs.manualMinutes.value=10; c.calculate();
  assert.match(c.output.exceptionThreshold.textContent, /all review rates/);
});
