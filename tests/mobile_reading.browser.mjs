// A narrow column can pass every overflow check. Measure the text inside it.
import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const examples = JSON.parse(await readFile(new URL('fixtures/study_examples.json', import.meta.url)));
const routes = await Promise.all(examples.map(async ({file,anchor}) => {
  const path = (await readFile(file,'utf8')).match(/^permalink: (\S+)/m)[1];
  return [path+'#'+anchor, 'p'];
}));
routes.push(
  ['/atlas/maps/procure-to-pay-map/', '.note-subtitle'],
  ['/labs/enterprise-context/atp/#atp-scope-comparison', 'p'],
  ['/labs/enterprise-context/pricing/', '.dk-lead'],
  ['/labs/enterprise-context/sales-order/', '.research-canvas__hero-copy p'],
  ['/atlas/concepts/sap-event-driven-architecture/', 'main > p']
);

const {server,baseUrl} = await startStaticServer(resolve(process.argv[2] || '_site'));
const browser = await launchBrowser();
const failures = [];
const out = process.argv[3];
if (out) await mkdir(out, {recursive:true});
try {
  const page = await browser.newPage({isMobile:true, reducedMotion:'reduce', viewport:{width:390,height:844}});
  await page.route('**/*', r => r.request().url().startsWith(baseUrl) ? r.continue() : r.abort());
  for (const [route,selector] of routes) {
    const response = await page.goto(baseUrl+route);
    assert.equal(response.status(),200,route);
    const viewport = await page.locator('meta[name=viewport]').getAttribute('content');
    assert.match(viewport,/width\s*=\s*device-width/i,route);
    assert.match(viewport,/initial-scale\s*=\s*1(?:\.0+)?(?:\s*,|$)/i,route);
    assert.doesNotMatch(viewport,/maximum-scale|user-scalable\s*=\s*(no|0)/i,route);
    await page.evaluate(() => document.fonts.ready);
    const answer = page.locator('details.study-answer:visible').first();
    const hasAnswer = !!(await answer.count());
    if (hasAnswer && !(await answer.evaluate(el => el.open))) await answer.locator('summary').click();
    for (const width of [430,390,375,360,320,390]) {
      await page.setViewportSize({width,height:844});
      await page.waitForTimeout(120);
      const measures = await page.evaluate(selector => {
        const heading = document.querySelector(':target') || document.querySelector('main h1');
        const after = el => heading.compareDocumentPosition(el) & Node.DOCUMENT_POSITION_FOLLOWING;
        const visible = el => el.getBoundingClientRect().width > 0;
        const first = [...document.querySelectorAll(selector)].find(el => after(el) && visible(el));
        const errors = [];
        const gutter = innerWidth <= 360 ? 12 : 16;
        function check(el, kind, indent=0) {
          if (!el) return errors.push('missing '+kind);
          const {left,right} = el.getBoundingClientRect();
          const font = parseFloat(getComputedStyle(el).fontSize);
          if (Math.abs(left-gutter-indent)>1 || Math.abs(innerWidth-right-gutter)>1 || font<17)
            errors.push({kind,left,rightInset:innerWidth-right,font});
        }
        check(first,'prose');
        const steps = [...document.querySelectorAll('.atlas-process-map__steps > li > :is(span, small)')].filter(visible);
        for (const step of steps) check(step,'step');
        const answer = document.querySelector('details.study-answer[open] .study-answer__body p');
        if (answer) check(answer,'answer',10);
        if (document.documentElement.scrollWidth > innerWidth+1) errors.push('page overflow');
        return {viewport:innerWidth,steps:steps.length,answer:!!answer,errors};
      },selector);
      if (hasAnswer && !measures.answer) measures.errors.push('missing open answer');
      if (measures.viewport !== width || measures.errors.length) failures.push({route,width,...measures});
      if (width===320) console.log(route, measures);
    }
    // Stress rem-based text and spacing independently of pinch zoom.
    await page.addStyleTag({content:'html { font-size: 200% !important; }'});
    for (const width of [390,320]) {
      await page.setViewportSize({width,height:844});
      await page.waitForTimeout(120);
      const enlarged = await page.evaluate(() => {
        const root = document.documentElement;
        const clipped = [...document.querySelectorAll('main :is(h1,h2,h3,p,summary,.atlas-process-map__steps > li)')]
          .filter(el => el.clientWidth && el.scrollWidth > el.clientWidth+2 && !el.closest('.table-scroll, .study-table'))
          .map(el => el.innerText.slice(0,50));
        return {size:parseFloat(getComputedStyle(root).fontSize), overflow:root.scrollWidth-innerWidth, clipped};
      });
      if (enlarged.size < 32 || enlarged.overflow>1 || enlarged.clipped.length) failures.push({route,width,enlarged});
    }
    await page.setViewportSize({width:390,height:844});
  }
  // Inspect the end of the page too. A full-width canvas can leave its siblings flush.
  const samples = [
    ['pricing','/labs/enterprise-context/pricing/', '.dk-lead'],
    ['related','/labs/enterprise-context/shipping/', '.semantic-related'],
    ['case','/labs/business-ai/cases/#lc-waikiki-smartbot', '#lc-waikiki-smartbot .case-evidence-list'],
    ['trace','/labs/enterprise-context/sales-processes/control-plane/#sd-con', '#sd-con .scp-trace'],
    ['returns','/labs/enterprise-context/sales-processes/control-plane/returns-claims/', '.spa-card:has(.spa-code)'],
    ['clock','/atlas/concepts/data-federation/', '.study-evidence__stages']
  ];
  for (const [name,path,selector] of samples) {
    await page.goto(baseUrl+path);
    await page.evaluate(() => document.fonts.ready);
    const block = page.locator(selector).first();
    await block.waitFor({state:'visible'});
    for (const width of [1440,1024,768,641,640,390,320]) {
      await page.setViewportSize({width,height:844});
      await page.waitForTimeout(140);
      await block.evaluate((el,name) => {
        const subject = name==='pricing' ? document.querySelector('main h1') : el;
        window.scrollBy({top:subject.getBoundingClientRect().top-100,behavior:'instant'});
      },name);
      await page.waitForTimeout(120);
      const issues = await block.evaluate((el,name) => {
        const view = document.documentElement.clientWidth;
        const rect = el.getBoundingClientRect();
        const min = innerWidth<=360 ? 12 : innerWidth<=640 ? 16 : 24;
        const errors = [];
        if (rect.left < min-1 || view-rect.right < min-1) errors.push(['gutter',rect.left,view-rect.right]);
        if (el.scrollWidth>el.clientWidth+1 || document.documentElement.scrollWidth>view+1) errors.push('overflow');
        if (name==='pricing' && innerWidth<=640) {
          const [a,b] = [...document.querySelectorAll('.dk-lane')].map(x=>x.querySelectorAll('strong'));
          for (const [i,value] of a.entries()) {
            if (Math.abs(value.getBoundingClientRect().top-b[i].getBoundingClientRect().top)>1)
              errors.push('unaligned pricing values');
          }
        }
        if (name==='case') {
          if (innerWidth<=640 && rect.width<view-2*min-1) errors.push('nested padding');
          for (const row of el.children) {
            const title = row.querySelector('strong').getBoundingClientRect();
            const detail = row.querySelector('small').getBoundingClientRect();
            if (detail.left<title.right+4 && detail.top<title.bottom+2) errors.push('run-in label');
          }
        }
        if (name==='clock') {
          const [a,b] = [...el.querySelectorAll('dd')].map(x=>x.getBoundingClientRect());
          if (a.right <= b.left && Math.abs(a.top-b.top)>1) errors.push('unaligned values');
        }
        if (name==='returns') {
          const code = el.querySelector('.spa-code').getBoundingClientRect();
          const kind = el.querySelector('.spa-kind').getBoundingClientRect();
          if (kind.top < code.bottom && kind.left < code.right+4) errors.push('joined code and label');
        }
        if (name==='trace' && innerWidth<=640 && el.querySelector('p').clientWidth<view*0.7)
          errors.push('narrow step');
        if (name==='trace' && innerWidth>900) {
          for (const title of document.querySelectorAll('.scp-process__head > div')) {
            if (title.clientWidth < title.parentElement.clientWidth*0.28) errors.push('compressed title');
          }
        }
        return errors;
      },name);
      if (issues.length) failures.push({name,width,issues});
      if (out && [320,390,768,1440].includes(width))
        await page.screenshot({path:resolve(out,name+'-'+width+'.png'),animations:'disabled'});
    }
  }
  await page.close();
  assert.deepEqual(failures,[]);
  console.log('Reading checks passed for',routes.length,'articles and',samples.length,'component checks across seven widths.');
} finally {
  await browser.close();
  server.close();
}
