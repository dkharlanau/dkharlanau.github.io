import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const [root='_site', out='reports/local-review/examples'] = process.argv.slice(2);
const cases = JSON.parse(await readFile(new URL('fixtures/study_examples.json',import.meta.url)));
const {server, baseUrl} = await startStaticServer(resolve(root));
const browser = await launchBrowser();
const errors = [];
const check = (ok, label) => { if (!ok) errors.push(label); };
await mkdir(out, {recursive:true});

try {
  for (const javaScriptEnabled of [true, false]) {
    const page = await browser.newPage({javaScriptEnabled, reducedMotion:'reduce', viewport:{width:390,height:844}});
    page.on('pageerror', e => errors.push(e.message));
    await page.route('**/*', r => r.request().url().startsWith(baseUrl) ? r.continue() : r.abort());
    for (const item of cases) {
      const path = (await readFile(item.file, 'utf8')).match(/^permalink: (\S+)/m)[1];
      const url = path+'#'+item.anchor;
      if (javaScriptEnabled) {
        await page.goto(baseUrl+'/ask/');
        await page.locator('#desk-input:enabled').fill(item.question);
        await page.locator('#desk-form [type=submit]').click();
        await page.locator('#desk-answer:not([hidden])').waitFor();
        const links = await page.locator('#desk-answer a[href^="https://dkharlanau.github.io/"]').evaluateAll(a=>a.map(x=>x.href));
        check(links[0]==='https://dkharlanau.github.io'+url, [item.question, links]);
      }
      await page.goto(baseUrl+url);
      assert.equal(await page.evaluate(() => matchMedia('(scripting: enabled)').matches),javaScriptEnabled);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(300);
      const heading = page.locator('#'+item.anchor);
      const pos = await heading.evaluate(h=>[h.getBoundingClientRect().top,document.querySelector('.site-header').getBoundingClientRect().bottom]);
      check(pos[0]>=pos[1]-1 && pos[0]<350,[url,javaScriptEnabled,'target',pos]);
      const prompts = page.locator('details.study-answer').filter({has:page.locator('summary')});
      const active = [];
      for (const prompt of await prompts.all()) {
        if (await prompt.evaluate((d,id) => {
          const start=document.getElementById(id);
          const next=[...document.querySelectorAll('h2')].find(h=>start.compareDocumentPosition(h)&4);
          return !!(start.compareDocumentPosition(d)&4) && (!next || !!(d.compareDocumentPosition(next)&4));
        }, item.anchor)) active.push(prompt);
      }
      assert.equal(active.length,item.answers.length,url);
      for (const [i,prompt] of active.entries()) {
        const summary=prompt.locator('summary');
        await summary.focus();
        await page.keyboard.press('Enter');
        const answer=prompt.locator('.study-answer__body');
        check(await answer.isVisible() && (await answer.innerText()).includes(item.answers[i]),[url,i,'reveal']);
        await page.keyboard.press('Space');
        check(!(await answer.isVisible()),[url,i,'close']);
        await summary.blur();
      }
      for (const width of [1440,768,390,320,1440]) {
        await page.setViewportSize({width,height:1000});
        await page.waitForTimeout(150);
        await heading.evaluate(h=>h.scrollIntoView({behavior:'instant'}));
        await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
        const geometry = await heading.evaluate(start => {
          const next = [...document.querySelectorAll('h2')].find(h => start.compareDocumentPosition(h)&4);
          const elements = [...document.querySelectorAll('.atlas-process-map, .study-evidence, .study-table, .ecg-rail__branch')]
            .filter(el => (start.compareDocumentPosition(el)&4) && (!next || (el.compareDocumentPosition(next)&4)));
          return {
            gap: start.getBoundingClientRect().top - document.querySelector('.site-header').getBoundingClientRect().bottom,
            overflow: [document.documentElement,...elements].map(el=>el.scrollWidth-el.clientWidth),
          };
        });
        check(geometry.gap>=-1 && geometry.gap<250 && geometry.overflow.every(x=>x<=1),[url,width,geometry]);
        if (javaScriptEnabled && [1440,390,320].includes(width)) {
          await page.screenshot({path:out+'/'+item.anchor+'-'+width+'.png',animations:'disabled'});
        }
      }
      await page.setViewportSize({width:390,height:844});
      console.log(item.anchor,{javaScriptEnabled,pos,answers:active.length});
    }
    await page.close();
  }
  assert.deepEqual(errors,[]);
} finally {
  await browser.close();
  server.close();
}
