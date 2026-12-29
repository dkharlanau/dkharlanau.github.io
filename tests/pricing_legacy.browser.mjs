// Exercise retained Pricing deep links and optional material in the built site.
import assert from 'node:assert/strict';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const {server, baseUrl} = await startStaticServer(resolve(process.argv[2] || '_site'));
const browser = await launchBrowser();
try {
  for (const javascriptEnabled of [true, false]) {
    const context = await browser.newContext({viewport: {width: 390, height: 844}, javaScriptEnabled: javascriptEnabled});
    await context.route('**/*', request => new URL(request.request().url()).origin === baseUrl
      ? request.continue() : request.abort());
    const page = await context.newPage();
    for (const fragment of ['article-author-name', 'study-title', 'study-sales-pricing', 'page-faq-title']) {
      await page.goto(baseUrl + '/labs/enterprise-context/pricing/#' + fragment, {waitUntil: 'domcontentloaded'});
      const target = page.locator('#' + fragment);
      await target.waitFor({state: 'visible', timeout: 5000});
      assert.equal(await target.count(), 1, fragment);
    }
    await page.goto(baseUrl + '/labs/enterprise-context/pricing/', {waitUntil: 'domcontentloaded'});
    const panel = page.locator('details[aria-label="Earlier pricing practice and reference links"]');
    await panel.locator('summary').first().click();
    await page.getByRole('heading', {name: 'Earlier reference links'}).waitFor({state: 'visible'});
    const skill = panel.locator('details.study-skill').first();
    await skill.locator('> summary').click();
    const answer = skill.locator('details.study-answer').first();
    await answer.locator('> summary').click();
    const text = answer.locator('.study-answer__body p').first();
    await text.waitFor({state:'visible'});
    for (const [width,gutter] of [[390,16],[320,12]]) {
      await page.setViewportSize({width,height:844});
      const {x,width:measure} = await text.boundingBox();
      assert.ok(Math.abs(x-gutter-10)<=1 && Math.abs(width-x-measure-gutter)<=1,
        JSON.stringify({width,x,measure,javascriptEnabled}));
    }
    assert.ok(await panel.locator('a[href="https://help.sap.com/docs/PRODUCT_ID/19d48293097f4a2589433856b034dfa5/27072c300bcb425586e8da6f133f7a6f.html"]').count());
    assert.ok(await panel.locator('a[href="https://stoolkit.blogspot.com/2020/03/pricing-explained.html"]').count());
    assert.equal(await page.evaluate(() => matchMedia('(scripting: enabled)').matches), javascriptEnabled);
    await context.close();
  }
  console.log('Pricing legacy anchors and reference links passed with and without JavaScript.');
} finally {
  await browser.close();
  await new Promise(resolveClose => server.close(resolveClose));
}
