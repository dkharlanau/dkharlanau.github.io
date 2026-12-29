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

// Exercise the transition that a close-then-open test misses. An exclusive
// group can collapse several hundred pixels above the newly focused control.
async function compareAnswers(page, prompts, item, javaScriptEnabled, input) {
  await page.setViewportSize({width:320,height:640});
  await page.waitForTimeout(200);
  for (const [i, prompt] of prompts.entries()) {
    const summary = prompt.locator('summary');
    // Start with a visible target. Never scroll the answer into view after activation.
    if (i===0 || input==='pointer') {
      await summary.evaluate(el=>el.scrollIntoView({block:'center',behavior:'instant'}));
    }
    if (input === 'pointer') {
      await summary.click();
    } else {
      if (i === 0) await summary.focus();
      // Some answers contain links. Traverse them without bypassing focus order.
      if (i>0) {
        await page.keyboard.press('Tab');
        for (let hop = 0; hop < 20 && !(await summary.evaluate(el=>el===document.activeElement)); hop++) {
          assert.ok(await prompts[i-1].evaluate(el=>el.contains(document.activeElement)), item.anchor+' unexpected tab stop');
          await page.keyboard.press('Tab');
        }
      }
      assert.ok(await summary.evaluate(el=>el===document.activeElement), item.anchor+' keyboard order');
      await page.keyboard.press('Enter');
    }
    await page.waitForTimeout(150);
    const measure = () => prompt.evaluate(d => {
      const s = d.querySelector('summary');
      const body = d.querySelector('.study-answer__body');
      const first = body.querySelector('p, th, li') || body;
      return {
        top:s.getBoundingClientRect().top,
        summaryBottom:s.getBoundingClientRect().bottom,
        header:document.querySelector('.site-header').getBoundingClientRect().bottom,
        line:first.getBoundingClientRect().top + parseFloat(getComputedStyle(first).lineHeight),
        bottom:innerHeight, focused:document.activeElement===s, open:d.open,
        overflow:Math.max(document.documentElement.scrollWidth-innerWidth,
          ...[...d.querySelectorAll('.study-table, .study-answer__body')].map(el=>el.scrollWidth-el.clientWidth))
      };
    });
    let state = await measure();
    const previousOpen = i===0 || await prompts[i-1].evaluate(d=>d.open);
    // The native, script-free control cannot guarantee automatic scrolling
    // when its complete summary was already visible. Verify that the answer
    // is reachable by ordinary keyboard scrolling, with focus and the earlier
    // answer retained. The enhanced mode still must reveal the line unaided.
    if (!javaScriptEnabled && input==='keyboard' && state.line>state.bottom+1) {
      check(state.open && state.focused && previousOpen && state.top>=state.header-1 &&
        state.summaryBottom<=state.bottom+1 && state.overflow<=1, [item.anchor,'native before scroll',i,state]);
      let scrolls = 0;
      while (state.line>state.bottom+1 && scrolls<3) {
        await page.keyboard.press('ArrowDown');
        await page.waitForTimeout(150);
        state = await measure();
        scrolls++;
      }
      check(i===0 || await prompts[i-1].evaluate(d=>d.open),
        [item.anchor,'native prior answer after scroll',i]);
      console.log('Native keyboard scroll',item.anchor,i,scrolls);
    }
    check(state.open && previousOpen && state.top>=state.header-1 &&
      state.summaryBottom<=state.bottom+1 && state.line<=state.bottom+1 && state.overflow<=1 && (input!=='keyboard'||state.focused),
      [item.anchor,javaScriptEnabled,input,i,previousOpen,state]);
    if (javaScriptEnabled && input==='keyboard') {
      await page.screenshot({path:out+'/'+item.anchor+'-open-'+(i+1)+'.png'});
    }
  }
  for (const d of [...prompts].reverse()) {
    if (await d.evaluate(el=>el.open)) await d.locator('summary').click();
  }
}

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
        // A document with scripting disabled will not run animation callbacks.
        await page.waitForTimeout(80);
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
      if (active.length>1) {
        for (const input of ['keyboard','pointer']) {
          await compareAnswers(page,active,item,javaScriptEnabled,input);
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
