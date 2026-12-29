// Run against a local Jekyll build or a deployed Pages origin.
import assert from 'node:assert/strict';
import {mkdir, readFile} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const [root='_site', out='reports/local-review/comparisons'] = process.argv.slice(2);
const remote = root === 'https://dkharlanau.github.io';
const {server,baseUrl} = remote ? {baseUrl:root} : await startStaticServer(resolve(root));
const browser = await launchBrowser();
const cases = [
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
    const buttons = panel.getByRole('button');
    assert.equal(await buttons.count(),results.length);
    const status = panel.getByRole('status');
    const heading = page.locator('#'+anchor);
    await page.waitForTimeout(300);
    assert.ok(await heading.evaluate(h=>h.getBoundingClientRect().top >=
      document.querySelector('.site-header').getBoundingClientRect().bottom-1),name+' anchor');
    const windows = remote ? [390,1440] : [1440,390,320,768];
    for (const width of windows) {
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
        if (i===results.length-1 && width===390) {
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
          return {
            fit:document.documentElement.scrollWidth<=innerWidth+1 &&
              [p,...find('choice'),...labels].every(el=>el.scrollWidth<=el.clientWidth+1) &&
              find('choice').every(b=>b.offsetHeight>=44),
            current:active?.textContent ?? null,
            aligned:!marker || (active ? Math.abs(rect(marker).left+8-rect(active).left-rect(active).width/2)<2 : marker.hidden),
            bars:find('fill').map(fill=>Math.round(100*rect(fill).width/rect(bar).width)),
            limit:find('limit').map(m=>Math.round(100*(rect(m).right-rect(bar).left)/rect(bar).width))
          };
        });
        assert.ok(check.fit && check.aligned,JSON.stringify([name,width,i,check]));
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
    await page.emulateMedia({reducedMotion:'no-preference'});
    await plain.goto(url);
    assert.equal(await plain.locator('.study-comparison').count(),0);
    assert.ok((await plain.locator('main').innerText()).includes(fallback),name+' fallback');
    assert.ok(await plain.evaluate(id=>[...document.querySelectorAll('script[type="application/ld+json"]')]
      .some(s=>{const o=JSON.parse(s.textContent);return o['@type']==='LearningResource' &&
        o.url.endsWith('#'+id) && o.citation && document.body.textContent.includes(o.description);}),anchor),name+' metadata');
    console.log('PASS',url,windows,results.length,'cases, keyboard, reduced motion, JS off, schema');
  }
  if (!remote) {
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
