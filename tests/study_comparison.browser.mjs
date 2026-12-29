// Run against a local Jekyll build or a deployed Pages origin.
import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const [root='_site', out='reports/local-review/comparisons'] = process.argv.slice(2);
const remote = root === 'https://dkharlanau.github.io';
const {server,baseUrl} = remote ? {baseUrl:root} : await startStaticServer(resolve(root));
const browser = await launchBrowser();
// Expected checkpoints or percentages of a common scale, independent of
// the article's data attributes. A missing observation has no marker.
const plots = {
  'triage-timeline': ['History','Log','Request'],
  'two-recovery-owners': ['In flight','Order',null],
  'regression-coverage': [25,100],
  'release-proof': ['Import','Send','Task'],
  'allowance-cutover': [83,58],
  'cutover-owner': ['ECC','Transfer','S/4'],
  'event-ordering': [100,60],
  'cutover-duplicate': ['Sender','Receiver','Receipt'],
  'consolidation-window': [50,75,88],
  'packing-queue': [80,95],
  'ewm-dock-proof': ['Pick','Stage','Issue'],
  'scale-break': [99,90,91],
  'inspection-release': [0,80,100],
  'usage-reconciliation': [71,100],
  'mapping-meaning': ['Source','Code','Rule'],
  'buffer-gap': [100,33],
  'supplier-scope': ['Scope','Payload','Target'],
  'missing-task-clock': [25,83],
  'capacity-gap': [100,67],
  'friday-promise': [100,60],
  'delta-handoff': ['Replica', 'Change'],
  'margin-lineage': ['Cost', 'Report'],
  'supplier-denominator': [30, 100],
  'open-order-measures': [40, 20],
  'replay-decision': ['Mapping', 'Order'],
  'outbox-crash': ['Order', 'Outbox'],
  'request-intent': ['Result', 'Intent'],
  'nested-retry-budget': [25, 100],
  'invoice-event-evidence': ['Queue', 'Notice', null],
  'accepted-import': ['Accept', 'Result'],
  'idoc-direction': ['Port', 'Inbound', 'Posting'],
  'approval-activation': ['Approval', 'Hub'],
  'adapter-failure': ['Mapping', 'Call'],
  'decorator-trace': ['Send', 'Trace'],
  'partner-eligibility': ['Status', 'Flag', 'Scope'],
  'rap-failed-key': ['Rule', 'Key', 'Message'],
  'rollback-boundary': ['Prepare', 'Send'],
  'invoice-contract': ['Catalog', 'Publish', 'Queue'],
  'green-order-gap': ['Order', 'Broker', 'Picking'],
  'price-recovery': [67, 100]
};
const fixtures = JSON.parse(await readFile(new URL('fixtures/study_examples.json',import.meta.url)));
const cases = [
  ...Object.keys(plots).map(anchor => {
    const {file,answers} = fixtures.find(item=>item.anchor===anchor);
    assert.equal(answers.length,plots[anchor].length);
    return [anchor,file,answers];
  }),
  ['atp', 'labs/enterprise-context/atp/index.html', ['20 by day 5, 60 by day 10','20 by day 5, 20 by day 10','60 by day 5, 60 by day 10'], 'receipt of 50'],
  ['material', 'labs/enterprise-context/master-data/customer-material/index.html', ['cannot locate','Trace the interface','still unproven'], 'AX-4711'],
  ['split', 'labs/enterprise-context/sales-diagnostics/index.html', ['before transfer','Matching inputs'], 'payment terms'],
  ['freshness', 'atlas/concepts/data-federation.md', ['10 minutes left','Too old by 15'], '08:40'],
  ['job', '_blog/how-to-automate-sap-background-job-monitoring-and-restart-safely.md', ['before this order','survived the cancellation'], 'Run B']
];
const errors = [];
await mkdir(out,{recursive:true});

async function open(options) {
  const page = await browser.newPage({viewport:{width:390,height:844},...options});
  page.setDefaultTimeout(10000);
  page.on('pageerror',e=>errors.push(e.message));
  page.on('response',r=>{ if (r.url().startsWith(baseUrl+'/') && r.status()>=400) errors.push(r.url()); });
  return page;
}
try {
  const page = await open({reducedMotion:'no-preference'});
  const plain = await open({javaScriptEnabled:false});
  for (const [name,file,results,fallback] of cases) {
    const source = await readFile(file,'utf8');
    const path = source.match(/^permalink: (\S+)/m)[1];
    const anchor = source.match(/^  anchor: (\S+)/m)[1];
    const url = baseUrl+path+'#'+anchor;
    await page.goto(url);
    await page.evaluate(()=>document.fonts.ready);
    const panel = page.locator('.study-comparison');
    await panel.waitFor();
    if (file.startsWith('_blog/') && plots[name]) {
      assert.equal(await page.locator('#on-this-page a[href="#'+anchor+'"]').count(),1);
    }
    const buttons = panel.getByRole('button');
    assert.equal(await buttons.count(),results.length);
    // Unquoted clock labels can be interpreted as sexagesimal numbers by Jekyll.
    if (name==='missing-task-clock') assert.deepEqual(await buttons.allTextContents(),['09:15','09:50']);
    if (name==='consolidation-window') assert.deepEqual(await buttons.allTextContents(),['15:00','15:30','15:45']);
    const status = panel.getByRole('status');
    const heading = page.locator('#'+anchor);
    await page.waitForTimeout(300);
    assert.ok(await heading.evaluate(h=>h.getBoundingClientRect().top >=
      document.querySelector('.site-header').getBoundingClientRect().bottom-1),name+' anchor');
    const windows = remote ? [390,1440] : [1440,390,320,768];
    for (const width of windows) {
      await page.emulateMedia({reducedMotion:width===390 ? 'no-preference' : 'reduce'});
      await page.setViewportSize({width,height:width===1440?980:844});
      await panel.evaluate(p=>p.scrollIntoView({block:'center',behavior:'instant'}));
      await page.waitForTimeout(200);
      for (const [i,result] of results.entries()) {
        const button = buttons.nth(i);
        if (i===0) await button.focus();
        else await page.keyboard.press('Tab');
        assert.ok(await button.evaluate(el=>el===document.activeElement),name+' tab order');
        await page.keyboard.press('Enter');
        assert.equal(await button.getAttribute('aria-pressed'),'true');
        assert.equal(await panel.locator('[aria-pressed=true]').count(),1);
        assert.ok((await status.innerText()).includes(result),name+' '+result);
        if (name==='allowance-cutover') {
          const pair = ['100 included, 20 chargeable','70 included, 50 chargeable'][i];
          assert.equal(await status.textContent(),pair+'. '+result);
          assert.equal(await status.locator('.visually-hidden').textContent(),pair+'. ');
          const labels = panel.locator('.study-comparison__legend > *');
          assert.deepEqual(await labels.allTextContents(),pair.split(', '));
          assert.equal(await panel.locator('.study-comparison__partition').count(),1);
        }
        if (i===results.length-1 && width===390 && plots[name]?.[i]!==null) {
          assert.ok(await panel.evaluate(p=>p.getAnimations({subtree:true}).length>0),name+' transition');
        }
        await panel.evaluate(async p=>{ await Promise.all(p.getAnimations({subtree:true}).map(a=>a.finished)); });
        const check = await panel.evaluate(p=>{
          const rect = el=>el.getBoundingClientRect();
          const find = s=>[...p.querySelectorAll('.study-comparison__'+s)];
          const bar = find('bar')[0];
          const labels = find('stage');
          const marker = find('marker')[0];
          const active = p.querySelector('.is-current');
          const focused = rect(document.activeElement);
          const header = rect(document.querySelector('.site-header'));
          return {
            focusVisible:focused.top>=header.bottom-1 && focused.bottom<=innerHeight+1,
            fit:document.documentElement.scrollWidth<=innerWidth+1 &&
              [p,...find('choice'),...labels].every(el=>el.scrollWidth<=el.clientWidth+1) &&
              find('choice').every(b=>b.offsetHeight>=44),
            current:active?.textContent ?? null,
            aligned:!marker || (active ? Math.abs(rect(marker).left+8-rect(active).left-rect(active).width/2)<2 : marker.hidden),
            bars:find('fill').map(fill=>Math.round(100*rect(fill).width/rect(bar).width)),
            limit:find('limit').map(m=>Math.round(100*(rect(m).right-rect(bar).left)/rect(bar).width))
          };
        });
        assert.ok(check.fit && check.aligned && check.focusVisible,JSON.stringify([name,width,i,check]));
        if (plots[name]) {
          const expected = plots[name][i];
          if (typeof expected === 'number') assert.deepEqual(check.bars,[expected],name);
          else assert.equal(check.current,expected,name);
        }
        if (name==='atp') assert.deepEqual(check.bars,[[33,100],[33,33],[100,100]][i]);
        if (name==='freshness') {
          assert.deepEqual(check.limit,[i===0?100:17]);
          assert.deepEqual(check.bars,[67]);
        }
        if (name==='material') assert.equal(check.current,[null,'SAP input','Saved item'][i]);
        if (name==='split') assert.equal(check.current,['Source','Transfer'][i]);
        if (name==='job') assert.equal(check.current,['Validate','Output'][i]);
        if (width!==768) await page.screenshot({path:out+'/'+name+'-'+width+'-'+i+'.png'});
      }
      await buttons.first().click();
    }
    await page.emulateMedia({reducedMotion:'reduce'});
    await buttons.last().click();
    // The site resets global colour transitions at the first paint.
    const motion = await panel.evaluate(async p=>{
      await new Promise(requestAnimationFrame);
      return p.getAnimations({subtree:true}).filter(a=>a.effect.getTiming().duration>1)
        .map(a=>[a.effect.target.className,a.transitionProperty]);
    });
    assert.deepEqual(motion,[]);
    await page.setViewportSize({width:320,height:640});
    assert.ok((await status.innerText()).includes(results.at(-1)));
    if (name==='scale-break' || name==='ewm-dock-proof') {
      // Widen the article without helping the component by scrolling it
      // into view. A second layout pass used to move focus off screen.
      const choice = buttons.last();
      await choice.focus();
      await page.waitForTimeout(350);
      await page.setViewportSize({width:1440,height:980});
      await page.waitForTimeout(150);
      assert.ok(await choice.evaluate(button=>{
        const box = button.getBoundingClientRect();
        return button===document.activeElement && box.bottom<=innerHeight &&
          box.top>=document.querySelector('.site-header').getBoundingClientRect().bottom;
      }),name+' focus after widening');
      // The focused control must not pull a reader back from another section.
      await page.mouse.wheel(0,-1900);
      await page.waitForTimeout(200);
      await page.setViewportSize({width:390,height:844});
      await page.waitForTimeout(200);
      assert.ok(await choice.evaluate(b=>b.getBoundingClientRect().top>innerHeight),name+' scroll away');
    }
    await page.emulateMedia({reducedMotion:'no-preference'});
    await plain.goto(url);
    assert.equal(await plain.locator('.study-comparison').count(),0);
    if (fallback) assert.ok((await plain.locator('main').innerText()).includes(fallback),name+' fallback');
    else {
      const disclosures = plain.locator('details[data-case]');
      assert.equal(await disclosures.count(),results.length);
      for (const [i,result] of results.entries()) {
        await disclosures.nth(i).locator('summary').click();
        assert.ok((await disclosures.nth(i).innerText()).includes(result),name+' fallback');
      }
    }
    assert.ok(await plain.evaluate(id=>[...document.querySelectorAll('script[type="application/ld+json"]')]
      .some(s=>{const o=JSON.parse(s.textContent);return o['@type']==='LearningResource' &&
        o.url.endsWith('#'+id) && o.citation && document.body.textContent.includes(o.description);}),anchor),name+' metadata');
    console.log('PASS',url,windows,results.length,'cases, keyboard, reduced motion, JS off, schema');
  }
  if (!remote) {
    const path = (await readFile(fixtures.find(f=>f.anchor==='capacity-gap').file,'utf8'))
      .match(/^permalink: (\S+)/m)[1];
    await page.route('**'+path,async r=>{
      const response = await r.fetch();
      await r.fulfill({response,body:(await response.text()).replace('data-remainder="still due"','data-remainder=""')});
    });
    await page.goto(baseUrl+path);
    assert.equal(await page.locator('.study-comparison').count(),0);
    assert.equal(await page.locator('[data-case]').count(),2);
    await page.route('**/retry-and-error-handling/',async r=>{
      const response = await r.fetch();
      await r.fulfill({response,body:(await response.text()).replace('data-max="16"','data-max="3"')});
    });
    await page.goto(baseUrl+'/atlas/concepts/retry-and-error-handling/');
    assert.equal(await page.locator('.study-comparison').count(),0);
    assert.equal(await page.locator('[data-case]').count(),2);
    await page.route('**/atp/',async r=>{
      const response = await r.fetch();
      await r.fulfill({response,body:(await response.text()).replace('data-early="20"','data-early="70"')});
    });
    await page.goto(baseUrl+'/labs/enterprise-context/atp/');
    assert.equal(await page.locator('.study-comparison').count(),0);
    assert.equal(await page.locator('[data-case]').count(),3);
  }
  assert.deepEqual(errors,[]);
  await page.close();
  await plain.close();
} finally {
  await browser.close();
  server?.close();
}
