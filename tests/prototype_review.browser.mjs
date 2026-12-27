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

try {
  const page = await visit();
  const el = selector => page.locator(selector);
  const choose = id => el('#review-case').selectOption(id);
  const body = () => el('#review-body').textContent();
  const save = async id => {
    const ready = page.waitForEvent('download');
    await el(id).click();
    return readFile(await (await ready).path(), 'utf8');
  };
  await el('#review-workspace').waitFor();
  assert.equal(await el('#board-rows tr').count(), 7);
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
  assert.deepEqual(requests, []);

  for (const width of [320, 390, 768, 921, 1280]) {
    await page.setViewportSize({ width, height: 850 });
    await page.evaluate(() => document.querySelectorAll('.prototype-review details').forEach(d => { d.open = true; }));
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'Overflow at ' + width);
    // A native select clips its value without overflowing the page.
    const clipped = await page.evaluate(() => {
      const pen = document.createElement('canvas').getContext('2d');
      const items = [];
      for (const select of document.querySelectorAll('#project-supply, #project-context, #project-load')) {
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
  await page.setViewportSize({ width: 390, height: 844 });
  await el('#review-jump').click();
  assert.ok(page.url().endsWith('#review-output'));
  const fallback = await visit({ javaScriptEnabled: false });
  assert.ok(await fallback.locator('#review-loading').isVisible());
  assert.ok(await fallback.locator('#bench-guide').isVisible());
  assert.ok(await fallback.locator('#use-the-skill a[download]').isVisible());
  assert.deepEqual(errors, []);
  console.log('Prototype review passed all cases, comparison, local files, clipboard fallback, responsive and manual checks.');
} finally {
  await browser.close();
}
