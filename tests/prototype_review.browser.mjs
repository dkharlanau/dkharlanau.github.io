import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { resolve, sep } from 'node:path';
import { chromium } from 'playwright-core';

const site = resolve('_site');
const origin = 'http://127.0.0.1';
const url = origin + '/labs/from-electronics-to-product/agent/';
const browser = await chromium.launch({ channel: 'chrome', headless: true });
const errors = [];

async function visit(options = {}) {
  const page = await browser.newPage(options);
  page.setDefaultTimeout(6000);
  page.on('pageerror', error => errors.push(error.message));
  await page.route('**/*', async route => {
    const { origin: host, pathname } = new URL(route.request().url());
    if (host !== origin) return route.abort();
    const path = resolve(site, '.' + pathname + (pathname.endsWith('/') ? 'index.html' : ''));
    if (!path.startsWith(site + sep)) return route.abort();
    await route.fulfill({ path, contentType: path.endsWith('.mjs') ? 'text/javascript' : undefined })
      .catch(() => route.fulfill({ status: 404 }));
  });
  await page.addInitScript(() => {
    Object.defineProperty(navigator, 'clipboard', {
      value: { writeText: async () => { throw new Error('Clipboard denied'); } }
    });
  });
  await page.goto(url);
  return page;
}

function downloadFrom(page) {
  return async id => {
    const ready = page.waitForEvent('download');
    await page.locator(id).click();
    return readFile(await (await ready).path(), 'utf8');
  };
}

async function exerciseCablePlan() {
  const page = await visit();
  const el = selector => page.locator(selector);
  const save = downloadFrom(page);
  await el('#trace-workspace').waitFor();
  await el('#harness-workspace').waitFor();
  const originalBoard = await el('#review-text').textContent();
  const originalTrace = await el('#trace-output').textContent();
  const requests = [];
  page.on('request', r => {
    if (['fetch', 'xhr', 'document', 'ping'].includes(r.resourceType())) requests.push(r.url());
  });
  const planStatus = () => el('#harness-status').textContent();
  assert.match(await planStatus(), /2 conflicts/);
  const original = await save('#save-harness');
  const select = value => el('#harness-rule').selectOption(value);
  await select('label');
  assert.match(await planStatus(), /1 conflict.*GP18/);
  assert.ok(!('tipMm' in JSON.parse(await save('#save-harness')).nets[0]));
  await select('simplify');
  assert.match(await planStatus(), /Keep power disconnected/);
  assert.equal(await save('#save-harness-report'), await el('#harness-output').textContent());
  await select('file');
  assert.ok(await el('#harness-result').isHidden());
  const checkPlan = text => el('#harness-import').setInputFiles({
    name: 'harness.json', mimeType: 'application/json', buffer: Buffer.from(text)
  });
  await checkPlan(original);
  await page.waitForFunction(() => document.querySelector('#harness-status').textContent.includes('2 conflicts'));
  assert.equal(await save('#save-harness'), original);
  const moved = JSON.parse(original);
  moved.nets.pop();
  moved.nets[0].headerPin = 25;
  await checkPlan(JSON.stringify(moved));
  await page.waitForFunction(() => document.querySelector('#harness-status').textContent.includes('Review the drawing'));
  assert.match(await planStatus(), /19.344 mm/);
  for (const bad of ['{}', '{', original.replace('button', '<img>'), ' '.repeat(32769)]) {
    await checkPlan(bad);
    await page.waitForFunction(() => document.querySelector('#harness-status').textContent.includes('unavailable'));
    assert.equal(await el('#harness-output').textContent(), '');
    assert.ok(await el('#harness-result').isHidden());
    assert.equal(await el('#harness-workspace img').count(), 0);
  }
  await select('original');
  assert.deepEqual(requests, []);
  assert.equal(await el('#review-text').textContent(), originalBoard);
  assert.equal(await el('#trace-output').textContent(), originalTrace);
  await el('#harness-rule').focus();
  await page.keyboard.press('Tab');
  assert.ok(await el('#harness-details summary').evaluate(node => node === document.activeElement));
  await page.keyboard.press('Space');
  assert.ok(await el('#harness-output').isVisible());
  await page.close();
}

try {
  await exerciseCablePlan();
  const page = await visit();
  const el = selector => page.locator(selector);
  const choose = id => el('#review-case').selectOption(id);
  const body = () => el('#review-body').textContent();
  const save = downloadFrom(page);
  await el('#review-workspace').waitFor();
  await el('#trace-workspace').waitFor();
  await el('#harness-workspace').waitFor();
  assert.equal(await el('#board-rows tr').count(), 8);
  const requests = [];
  page.on('request', req => {
    if (['fetch', 'xhr', 'document', 'ping'].includes(req.resourceType())) requests.push(req.url());
  });

  assert.match(await body(), /GPIO25 uses ADC2/);
  await el('#keep-review').click();
  await el('#project-pin').fill('32');
  assert.match(await body(), /25 → 32/);
  assert.equal(await el('#review-body .callout--warning').count(), 0);
  assert.match(await body(), /can clip/);
  const report = await save('#save-review');
  assert.match(report, /Earlier warning.*GPIO25/);
  assert.equal(report, await el('#review-text').textContent());
  await el('[data-copy-target="review-text"]').click();
  assert.match(await el('#copy-status').innerText(), /Clipboard access is unavailable/);
  assert.match(await page.evaluate(() => window.getSelection().toString()), /25 → 32/);

  const brief = await save('#save-input');
  assert.equal(JSON.parse(brief).pin, 32);
  await el('#project-board').selectOption('s3');
  assert.equal(await el('#project-pin').inputValue(), '');
  assert.equal(await el('#project-pinUse').inputValue(), 'none');
  const reopen = text => el('#review-import').setInputFiles({
    name: 'project.json', mimeType: 'application/json', buffer: Buffer.from(text)
  });
  await reopen(brief);
  await page.waitForFunction(() => document.querySelector('#project-pin').value === '32');
  await reopen('{"goal":"<script>"}');
  await page.waitForFunction(() => document.querySelector('#import-status').textContent.includes('unchanged'));
  assert.equal(await el('#project-pin').inputValue(), '32');
  await el('#project-pin').fill('-1');
  assert.ok(await el('#review-export').isHidden());
  assert.equal(await el('#review-text').textContent(), '');

  await choose('bus');
  assert.match(await body(), /5 V pull-up/);
  await el('#project-clockPin').fill('7');
  assert.match(await body(), /same RP2040 hardware/);
  await choose('swap');
  assert.match(await body(), /8 mA per-pin/);
  await choose('servo');
  assert.match(await body(), /-370 mA/);
  await choose('case');
  assert.match(await body(), /-0.9 mm/);
  await el('#project-openingMm').fill('15.101');
  assert.match(await body(), /0.001 mm/);
  await choose('beacon');
  assert.match(await body(), /D13 maps to GPIO48/);
  assert.equal(await el('#project-pin').getAttribute('inputmode'), 'text');
  assert.ok(await el('#project-headerPin').isHidden());
  await el('#project-pin').fill('3');
  assert.match(await el('#review-status').textContent(), /bare number/);
  assert.ok(await el('#review-export').isHidden());
  await el('#project-pin').fill('GPIO6');
  assert.match(await body(), /D3 maps to GPIO6/);
  assert.equal(JSON.parse(await save('#save-input')).pin, 'GPIO6');
  await choose('screen');
  assert.match(await body(), /GP19 is header position 25/);
  assert.match(await body(), /Position 19 is GP14/);
  assert.equal(await el('#project-pin').getAttribute('inputmode'), 'numeric');
  await el('#project-headerPin').fill('25');
  assert.doesNotMatch(await body(), /Position 19 is GP14/);
  await el('#project-clockPin').fill('10');
  assert.match(await body(), /same RP2040 SPI/);
  await el('#project-board').selectOption('nano-esp32');
  assert.ok(await el('#project-clockHeaderPin').isHidden());
  for (const key of ['pin', 'clockPin', 'headerPin', 'clockHeaderPin']) assert.equal(await el('#project-' + key).inputValue(), '');
  await choose('case');
  await el('#project-openingMm').fill('16');
  await el('#project-offsetMm').fill('0.5');
  assert.match(await body(), /-0\.05 mm reserve/);
  assert.match(await body(), /centre shift/);
  const saved = await save('#save-input');
  await choose('kit');
  await reopen(saved);
  await page.waitForFunction(() => document.querySelector('#project-offsetMm').value === '0.5');
  assert.match(await body(), /-0\.05 mm reserve/);
  await el('#project-board').selectOption('pico-w');
  assert.equal(await el('#project-offsetMm').inputValue(), '');
  await choose('kit');
  assert.match(await el('#review-title').innerText(), /Raspberry Pi Pico/);
  await el('#new-brief').click();
  assert.equal(await el('#project-goal').inputValue(), 'general');
  assert.equal(await el('#kit input:checked').count(), 0);
  await el('#project-context').selectOption('child');
  assert.match(await el('#review-title').innerText(), /Specialist/);
  await el('#project-supply').selectOption('mains');
  assert.match(await el('#review-text').textContent(), /Mains, high energy or exposed wiring/);
  assert.match(await el('#project-supply-hint').innerText(), /exposed wiring/);
  const boardReport = await el('#review-text').textContent();
  const traceReport = () => el('#trace-output').textContent();
  assert.match(await traceReport(), /Repeated acknowledgement/);
  const exported = JSON.parse(await save('#save-trace'));
  assert.equal(exported.source, 'example');
  assert.equal(exported.runs.length, 2);
  await el('#trace-rule').selectOption('0');
  assert.match(await traceReport(), /Fewer acknowledgements/);
  assert.doesNotMatch(await traceReport(), /Repeated acknowledgement/);
  assert.equal(await save('#save-trace-report'), await traceReport());
  assert.ok(JSON.parse(await save('#save-trace')).runs.every(r => r.steps.at(-1).actual === 0));
  await el('#trace-rule').selectOption('file');
  assert.ok(await el('#trace-result').isHidden());
  assert.equal(await traceReport(), '');
  const importTrace = text => el('#trace-import').setInputFiles({
    name: 'trace.json', mimeType: 'application/json', buffer: Buffer.from(text)
  });
  exported.source = 'simulation';
  exported.tested = 'Other build';
  await importTrace(JSON.stringify(exported));
  await el('#trace-output').waitFor();
  assert.match(await traceReport(), /Other build/);
  assert.match(await el('#trace-status').innerText(), /1 step needs review.*1 pair has/);
  assert.match(await traceReport(), /Repeated acknowledgement/);
  assert.equal(JSON.parse(await save('#save-trace')).source, 'simulation');
  for (const text of ['{', '{"target":"<img src=x>"}', ' '.repeat(4194305)]) {
    await importTrace(text);
    await page.waitForFunction(() => document.querySelector('#trace-status').textContent.includes('unavailable'));
    assert.equal(await traceReport(), '');
    assert.ok(await el('#save-trace').isHidden());
    assert.equal(await el('#trace-workspace img').count(), 0);
  }
  assert.equal(await el('#review-text').textContent(), boardReport);
  assert.deepEqual(requests, []);

  for (const width of [320, 375, 390, 430, 768, 921, 1024, 1280]) {
    await page.setViewportSize({ width, height: 850 });
    await page.evaluate(() => document.querySelectorAll('.prototype-review details').forEach(d => { d.open = true; }));
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'Overflow at ' + width);
    // A native select clips its value without overflowing the page.
    const clipped = await page.evaluate(() => {
      const pen = document.createElement('canvas').getContext('2d');
      const items = [];
      for (const select of document.querySelectorAll('#project-supply, #project-context, #project-load, #project-pinUse, #project-goal, #harness-rule, #trace-rule')) {
        const style = getComputedStyle(select);
        pen.font = [style.fontWeight, style.fontSize, style.fontFamily].join(' ');
        const space = select.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight) - 12;
        for (const option of select.options) {
          if (pen.measureText(option.label).width > space) items.push(option.label);
        }
      }
      return items;
    });
    assert.deepEqual(clipped, [], 'Safety choices clipped at ' + width + ' px · ' + clipped.join(', '));
  }
  await el('#trace-rule').selectOption('1');
  await el('#trace-rule').focus();
  await page.keyboard.press('Tab');
  assert.ok(await el('#trace-details summary').evaluate(node => node === document.activeElement));
  await page.keyboard.press('Space');
  assert.ok(await el('#trace-output').isVisible());
  assert.match(await traceReport(), /Repeated acknowledgement/);
  await page.setViewportSize({ width: 390, height: 844 });
  await el('#review-jump').click();
  assert.ok(page.url().endsWith('#review-output'));
  const fallback = await visit({ javaScriptEnabled: false });
  assert.ok(await fallback.locator('#review-loading').isVisible());
  assert.ok(await fallback.locator('#bench-guide').isVisible());
  assert.ok(await fallback.locator('#cable-check a[download]').isVisible());
  assert.ok(await fallback.locator('#harness-workspace').isHidden());
  assert.ok(await fallback.locator('#event-check').isVisible());
  assert.ok(await fallback.locator('#trace-workspace').isHidden());
  assert.ok(await fallback.locator('#event-check a[download]').isVisible());
  assert.ok(await fallback.locator('#use-the-skill a[download]').isVisible());
  assert.deepEqual(errors, []);
  console.log('Prototype review passed all cases, comparison, local files, clipboard fallback, responsive and manual checks.');
} finally {
  await browser.close();
}
