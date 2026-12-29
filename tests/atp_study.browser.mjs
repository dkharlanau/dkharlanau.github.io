import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const [root = '_site', out = 'reports/local-review/atp', mode = 'after'] = process.argv.slice(2);
const before = mode === 'before';
const route = '/labs/enterprise-context/atp/';
const section = '#classic-atp-worked-example';
const target = before ? section : '#atp-scope-comparison';
const {server, baseUrl} = await startStaticServer(resolve(root));
const browser = await launchBrowser();
await mkdir(out, {recursive:true});
try {
  for (const javascriptEnabled of [true, false]) {
    const page = await browser.newPage({javaScriptEnabled: javascriptEnabled, reducedMotion:'reduce', viewport:{width:390,height:844}});
    await page.route('**/*', r => {
      if (r.request().url().startsWith(baseUrl)) return r.continue();
      console.log('External resource excluded from offline test', new URL(r.request().url()).host);
      return r.abort();
    });
    if (!before && javascriptEnabled) {
      await page.goto(baseUrl+'/ask/');
      await page.locator('#desk-input:enabled').fill('Why can ATP confirm only 20 units when 100 are in stock?');
      await page.locator('#desk-form [type=submit]').click();
      const link = page.locator('#desk-answer a[href^="https://dkharlanau.github.io/"]').first();
      assert.equal(await link.getAttribute('href'), 'https://dkharlanau.github.io'+route+target);
    }
    await page.goto(baseUrl+route+target);
    assert.equal(await page.evaluate(() => matchMedia('(scripting: enabled)').matches),javascriptEnabled);
    await page.evaluate(() => document.fonts.ready);
    const block = page.locator(section);
    const pos = await page.locator(target).evaluate(el => ({
      top:el.getBoundingClientRect().top, header:document.querySelector('.site-header').getBoundingClientRect().bottom
    }));
    console.log({mode, javascriptEnabled, ...pos});
    if (!before) {
      assert.ok(pos.top >= pos.header-1 && pos.top < 400);
      const prompt = block.locator('summary');
      await prompt.focus();
      await page.keyboard.press('Enter');
      assert.match(await block.locator('details[open]').innerText(), /earlier sales requirement/);
      await page.keyboard.press('Space');
      assert.equal(await block.locator('details[open]').count(), 0);
      await prompt.blur();
    }
    for (const width of [1440, 1280, 1024, 768, 641, 640, 430, 390, 320, 375, 1440]) {
      await page.setViewportSize({width, height:900});
      const metrics = await block.evaluate(el => {
        const wrapper = el.querySelector('.study-table');
        return {width:innerWidth, overflow:document.documentElement.scrollWidth-innerWidth,
          table:wrapper.scrollWidth-wrapper.clientWidth,
          cells:[...el.querySelectorAll('tbody td,tbody th')].filter(c => !c.offsetHeight || c.scrollWidth > c.clientWidth + 1).length};
      });
      console.log(metrics);
      if ([1440,390,320].includes(width) && javascriptEnabled) {
        await page.setViewportSize({width, height:Math.ceil((await block.boundingBox()).height)+240});
        await block.evaluate(el => el.scrollIntoView({block:'center',behavior:'instant'}));
        await block.screenshot({path:out+'/'+mode+'-'+width+'.png'});
      }
      assert.ok(metrics.overflow <= 1);
      if (!before) assert.ok(metrics.table <= 1 && !metrics.cells);
    }
    await page.close();
  }
} finally {
  await browser.close();
  server.close();
}
