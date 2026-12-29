// Exercise the public page and its generated evidence through the real entry point.
import assert from 'node:assert/strict';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const {server, baseUrl} = await startStaticServer(resolve(process.argv[2] || '_site'));
const browser = await launchBrowser();
try {
  for (const width of [320, 390, 1440]) {
    const page = await browser.newPage({viewport: {width, height: 900}});
    await page.route('**/*', request => new URL(request.request().url()).origin === baseUrl
      ? request.continue() : request.abort());
    await page.goto(baseUrl + '/ask/', {waitUntil: 'domcontentloaded'});
    await page.locator('#desk-input:enabled').waitFor({timeout: 15000});
    await page.locator('#desk-input').fill('Can I retry an order after a timeout?');
    await page.locator('#desk-form [type="submit"]').click();
    await page.locator('#desk-answer:not([hidden])').waitFor();
    assert.ok(await page.locator('#desk-answer a[href^="https://dkharlanau.github.io/"]').count(), 'answer must link to a source');
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 2), 'page overflows');
    await page.close();
  }
  const page = await browser.newPage({javaScriptEnabled: false, viewport: {width: 390, height: 900}});
  await page.goto(baseUrl + '/ask/', {waitUntil: 'domcontentloaded'});
  assert.ok(await page.getByRole('link', {name: 'read the worked cases'}).isVisible());
  await page.close();
  console.log('Ask page returned a cited answer at three widths and retained its no-JavaScript link.');
} finally {
  await browser.close();
  await new Promise(resolveClose => server.close(resolveClose));
}
