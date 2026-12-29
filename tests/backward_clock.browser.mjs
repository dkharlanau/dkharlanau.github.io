import assert from 'node:assert/strict';
import {mkdir} from 'node:fs/promises';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const [root='_site', out='reports/local-review/animation'] = process.argv.slice(2);
await mkdir(out, {recursive:true});
const {server, baseUrl} = await startStaticServer(resolve(root));
const browser = await launchBrowser();
const shipping = '/labs/enterprise-context/shipping/#shipping-date-for-atp';
const atp = '/labs/enterprise-context/atp/#atp-scope-comparison';
const errors = [];
const viewport = {width:390, height:844};

async function open(options={}) {
  const page = await browser.newPage({viewport, reducedMotion:'no-preference', ...options});
  page.setDefaultTimeout(8000);
  page.on('pageerror', error => errors.push(error.message));
  await page.route('**/*', r => r.request().url().startsWith(baseUrl+'/') ? r.continue() : r.abort());
  await page.goto(baseUrl + shipping);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  assert.ok(await page.locator('#shipping-date-for-atp').evaluate(h =>
    h.getBoundingClientRect().top >= document.querySelector('.site-header').getBoundingClientRect().bottom - 1));
  return page;
}

try {
  const page = await open();
  const clock = page.locator('.backward-clock');
  const back = clock.getByRole('button', {name:'Back'});
  const play = clock.locator('button.btn--primary');
  const next = clock.getByRole('button', {name:'Next'});
  const current = () => page.locator('[data-backward-clock] [aria-current=step] time').innerText();
  const ratio = () => clock.locator('.backward-clock__progress').evaluate(p => parseFloat(p.style.width));
  const snap = name => page.screenshot({path:out+'/'+name+'.png'});
  assert.equal(await current(),'16:00');
  assert.equal(await ratio(),0);
  await snap('start-390');
  await back.focus();
  await page.keyboard.press('Tab');
  assert.ok(await play.evaluate(el=>el===document.activeElement));
  await page.keyboard.press('Enter');
  await page.waitForFunction(() => parseFloat(document.querySelector('.backward-clock__progress').style.width)>2);
  await page.keyboard.press('Space');
  const mid = await ratio();
  assert.ok(mid>0 && mid<44.45);
  await page.waitForTimeout(350);
  assert.equal(await ratio(),mid);
  assert.equal(await play.innerText(),'Resume');
  await play.click();
  await page.locator('[aria-current=step] time').filter({hasText:'14:00'}).waitFor();
  await next.click();
  assert.equal(await current(),'13:00');
  assert.equal(await play.innerText(),'Play');
  assert.equal(await clock.locator('b').innerText(),'14:00 − 60 min = 13:00');
  assert.ok(Math.abs(await ratio()-100*180/270)<0.001);
  for (const width of [320,390,768,1440]) {
    await page.setViewportSize({width,height:width===1440?990:844});
    await page.locator('#shipping-date-for-atp').evaluate(el=>el.scrollIntoView({behavior:'instant'}));
    await page.waitForTimeout(150);
    assert.equal(await current(),'13:00');
    assert.ok(await clock.evaluate(el=>{
      const times = [...el.querySelectorAll('.backward-clock__tick')]
        .filter(t=>getComputedStyle(t).visibility==='visible').map(t=>t.getBoundingClientRect());
      return document.documentElement.scrollWidth<=innerWidth+1 && times.length===4 &&
        times.every((t,i)=>t.left>=0 && t.right<=innerWidth && (!i || t.right<times[i-1].left)) &&
        [...el.querySelectorAll('button')].every(b=>b.offsetHeight>=44);
    }), 'clock geometry at '+width);
    await snap('loading-'+width);
  }
  await next.click();
  assert.equal(await current(),'11:30');
  assert.equal(await ratio(),100);
  assert.equal(await play.innerText(),'Replay');
  await snap('finish-1440');
  await play.click();
  assert.equal(await current(),'16:00');
  await page.waitForFunction(()=>document.querySelector('.backward-clock .btn--primary').textContent==='Replay',null,{timeout:12000});
  assert.equal(await current(),'11:30');
  await back.click();
  assert.equal(await current(),'13:00');
  await play.click();
  await page.emulateMedia({reducedMotion:'reduce'});
  await play.waitFor({state:'hidden'});
  await next.click();
  assert.equal(await current(),'11:30');
  await page.locator('a[href="'+atp+'"]').first().click();
  await page.waitForURL(baseUrl+atp);
  assert.equal(await clock.count(),0);
  await page.locator('#atp-requirement-date a[href="'+shipping+'"]').click();
  await page.waitForURL(baseUrl+shipping);
  await clock.waitFor();
  assert.equal(await clock.getByRole('button').count(),2);
  await page.goto(baseUrl+'/ask/');
  await page.locator('#desk-input:enabled').fill('If delivery is at 16:00 is a noon receipt too late for picking at 11:30?');
  await page.locator('#desk-form [type=submit]').click();
  const first = page.locator('#desk-answer a[href^="https://dkharlanau.github.io/"]').first();
  assert.equal(await first.getAttribute('href'),'https://dkharlanau.github.io'+shipping);
  assert.match(await page.locator('#desk-answer').innerText(), /30 minutes short/);
  await page.close();

  const plain = await open({javaScriptEnabled:false});
  assert.equal(await plain.locator('.backward-clock').count(),0);
  assert.deepEqual(await plain.locator('[data-backward-clock] time').allTextContents(),['16:00','14:00','13:00','11:30']);
  assert.match(await plain.locator('section:has(> header #shipping-date-for-atp)').innerText(),/30 minutes short/);
  await plain.screenshot({path:out+'/no-js-390.png'});
  await plain.close();

  const invalid = await open();
  await invalid.route('**/shipping/', async route => {
    const response = await route.fetch();
    await route.fulfill({response,body:(await response.text()).replace('<time>13:00</time>','<time>14:00</time>')});
  });
  await invalid.reload();
  assert.equal(await invalid.locator('[data-backward-clock] li').count(),4);
  assert.equal(await invalid.locator('.backward-clock').count(),0);
  await invalid.close();
  assert.deepEqual(errors,[]);
  console.log('PASS elapsed time, pause, keyboard, replay, resize, reduced motion, links, no JS and invalid sequence');
} finally {
  await browser.close();
  server.close();
}
