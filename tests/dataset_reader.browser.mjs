// Run against the production build. A working raw fallback can conceal a failed reader.
import assert from 'node:assert/strict';
import {resolve} from 'node:path';
import {readFile} from 'node:fs/promises';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const site = resolve(process.argv[2] || '_site');
const {server, baseUrl} = await startStaticServer(site);
const browser = await launchBrowser();
const cases = [
  ['DAMA/db_governance_decision_rights_v0_1', 'Expected Outcomes'],
  ['DAMA/db_governance_drift_detection_response_v0_1', 'Leading Indicators'],
  ['DAMA/db_governance_maturity_model_mdg_v0_1', 'Expected Outcomes'],
  ['DAMA/mdg_migration_data_architecture_v0_1', 'MDG migration / cutover / stabilization'],
  ['DAMA/mdg_tool_pack_v0_1', 'DecisionBlock'],
  ['TRIZ-bytes/TRIZ-01', 'Overview'],
  ['ams/ams-050', 'Overview'],
  ['ai-business-signals/aibs-001', 'Signal'],
];
const failures = [];
async function openPage(js, blockJSON = false) {
  const page = await browser.newPage({javaScriptEnabled: js, reducedMotion: 'reduce', viewport: {width: 320, height: 916}});
  page.setDefaultTimeout(5000);
  page.on('pageerror', e => failures.push(e.message));
  await page.route('**/*', r => {
    const url = new URL(r.request().url());
    if (url.origin !== baseUrl || (blockJSON && url.pathname.endsWith('.json'))) return r.abort();
    return r.continue();
  });
  return page;
}

try {
  const page = await openPage(true);
  for (const route of ['TRIZ-bytes', 'types/triz-byte', 'search']) {
    await page.goto(baseUrl + '/datasets/' + route + '/');
    const global = route === 'search';
    const filter = page.locator(global ? '#globalSearch' : '#datasetSearch');
    if (global) await page.selectOption('#globalDataset', 'TRIZ-bytes');
    for (const term of ['triz-07', 'TRIZ-07', 'Nested Doll']) {
      await filter.fill(term);
      const hits = await page.locator('.dataset-item:visible h2 a').evaluateAll(
        links => links.map(link => link.getAttribute('href')));
      assert.deepEqual(hits, ['/datasets/view/TRIZ-bytes/TRIZ-07/'], route + ' / ' + term);
    }
    await page.setViewportSize({width: 390, height: 916});
    const link = page.locator('.dataset-item:visible h2 a');
    await link.focus();
    await page.keyboard.press('Enter');
    await page.waitForURL(baseUrl + '/datasets/view/TRIZ-bytes/TRIZ-07/');
    assert.equal(await page.locator('.dataset-hero h1').innerText(), 'Nested Doll');
    await page.setViewportSize({width: 320, height: 916});
  }
  for (const [key, expected] of cases) {
    const route = '/datasets/view/' + key + '/';
    await page.goto(baseUrl + route);
    const view = page.locator('.dataset-view');
    await view.waitFor({timeout: 4000});
    const rendered = await view.innerText();
    assert.ok(rendered.includes(expected), key + ' missing ' + expected);
    assert.ok(!rendered.includes('[object Object]'), key);
    for (const field of await page.locator('.dataset-entry-lead [data-record-field]').allTextContents()) {
      // The raw record's meta.summary intentionally mirrors some intents.
      // Check duplicate reader paragraphs separately from the metadata inspector.
      assert.ok(!(await view.locator('p.dataset-lead').allTextContents()).includes(field),
        key + ' repeated static field');
    }
    for (const width of [1440, 390, 320]) {
      await page.setViewportSize({width, height: 916});
      await page.evaluate(async () => {
        await document.fonts.ready;
        await new Promise(done => requestAnimationFrame(() => requestAnimationFrame(done)));
        const title = document.querySelector('.dataset-hero h1');
        await Promise.allSettled(title.getAnimations().map(a => a.finished));
      });
      const box = await page.locator('.dataset-hero h1').boundingBox();
      assert.ok(box.x >= 16 && box.x + box.width <= width - 16 && box.height < 300, key + ' heading ' + width + ' ' + JSON.stringify(box));
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), key);
    }
    const open = page.getByRole('link', {name: /^Open JSON/});
    await open.focus();
    assert.ok(await open.evaluate(a => a === document.activeElement));
    await page.keyboard.press('Enter');
    await page.waitForURL(baseUrl + '/datasets/' + key + '.json', {timeout: 4000});
  }
  for (const js of [false, true]) {
    const offline = await openPage(js, true);
    await offline.goto(baseUrl + '/datasets/view/ams/ams-050/');
    const summary = offline.locator('details:has(code.language-json) summary');
    const source = offline.locator('details code.language-json');
    await source.waitFor({state: 'visible'});
    await summary.focus();
    await offline.keyboard.press('Enter');
    await source.waitFor({state: 'hidden'});
    await offline.keyboard.press('Enter');
    await source.waitFor({state: 'visible'});
    const record = JSON.parse(await readFile(resolve(site, 'datasets/ams/ams-050.json'), 'utf8'));
    assert.deepEqual(JSON.parse(await source.textContent()), record);
    await offline.close();
  }
  for (const route of ['command', 'specification']) {
    await page.goto(baseUrl + '/atlas/sap/development-patterns/' + route + '/#short-technical-specification');
    for (const width of [1440, 390, 320]) {
      await page.setViewportSize({width, height: 916});
      await page.locator(':target').evaluate(el => el.scrollIntoView({block: 'start', behavior: 'instant'}));
      const target = await page.locator(':target').boundingBox();
      const header = await page.locator('.site-header').boundingBox();
      assert.ok(target.y >= header.y + header.height - 1 && target.y < 400, route + ' anchor');
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), route);
    }
    assert.ok(await page.locator('#short-technical-specification + ul li').count() >= 4, route);
  }
  assert.deepEqual(failures, []);
  console.log('Verified dataset rendering, keyboard navigation, raw fallback and pattern specifications.');
} finally {
  await browser.close();
  server.close();
}
