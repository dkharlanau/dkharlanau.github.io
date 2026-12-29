// Check the real built homepage during resizing, including reduced motion.
import assert from 'node:assert/strict';
import {resolve} from 'node:path';
import {launchBrowser, startStaticServer} from '../scripts/visual_smoke_test.mjs';

const {server, baseUrl} = await startStaticServer(resolve(process.argv[2] || '_site'));
const browser = await launchBrowser();
try {
  for (const javascriptEnabled of [true, false]) {
    const context = await browser.newContext({
      viewport: {width: 390, height: 844}, isMobile: true,
      hasTouch: true, javaScriptEnabled: javascriptEnabled, reducedMotion: 'reduce',
    });
    await context.route('**/*', request => new URL(request.request().url()).origin === baseUrl
      ? request.continue() : request.abort());
    const page = await context.newPage();
    await page.goto(baseUrl + '/', {waitUntil: 'domcontentloaded'});
    if (javascriptEnabled) await page.addStyleTag({content: '*,*::before,*::after{animation-duration:.001s!important;animation-delay:0s!important;transition-duration:.001s!important;scroll-behavior:auto!important}'});
    await page.evaluate(async () => { if (document.fonts?.ready) await document.fonts.ready; });
    await page.waitForTimeout(300);
    await page.screenshot({fullPage: true, animations: 'disabled'});

    const headings = await page.locator('.home-pair h2').evaluateAll(nodes => nodes.map(node => node.id));
    assert.deepEqual(headings, ['experience-title', 'credentials-title', 'research-title', 'programmes-title']);
    const programmes = page.locator('.home-programmes__list > li');
    assert.equal(await programmes.count(), 4);
    assert.equal(await page.locator('.home-programmes img').count(), 0);
    for (const item of await programmes.all()) {
      const link = item.locator('a');
      assert.equal(await link.count(), 1);
      assert.ok(await link.locator('strong').innerText());
      assert.ok(await link.locator('small').innerText());
      assert.ok(await link.evaluate(el => el.offsetHeight >= 44 && getComputedStyle(el).textDecorationLine === 'none'));
    }
    // The profile and all four directories work with or without scripts.
    const disclosures = [
      ['#updates-title', '.home-updates__list a'],
      ['#home-learning-links-title', '.home-learning-links a'],
      ['#expertise-title', '.home-profile__tags a'],
      ['#home-ai-title', '#home-ai-prompt'],
    ];
    for (const [summary, content] of disclosures) {
      const control = page.locator(summary);
      const first = page.locator(content).first();
      assert.equal(await first.isVisible(), false);
      await control.press('Enter');
      assert.equal(await first.isVisible(), true);
      assert.equal(await control.evaluate(el => el.matches(':focus-visible') && getComputedStyle(el).outlineStyle !== 'none'), true);
    }
    assert.equal(await page.getByRole('button', {name: 'Copy prompt'}).isVisible(), javascriptEnabled);

    for (const width of [320, 390, 320, 375, 320, 360, 430, 768, 1024, 1280, 1440, 320]) {
      await page.setViewportSize({width, height: 844});
      const geometry = await page.evaluate(() => {
        const root = document.documentElement;
        const title = document.querySelector('#home-title');
        const content = document.querySelector('.focus-home').getBoundingClientRect();
        const rect = title.getBoundingClientRect();
        return {root: root.scrollWidth, viewport: root.clientWidth,
          heading: title.clientWidth, headingScroll: title.scrollWidth,
          left: content.left, right: root.clientWidth - content.right,
          titleLeft: rect.left, titleRight: root.clientWidth - rect.right};
      });
      assert.ok(geometry.root <= geometry.viewport + 2, JSON.stringify({javascriptEnabled, width, geometry}));
      assert.ok(geometry.headingScroll <= geometry.heading + 2, JSON.stringify({javascriptEnabled, width, geometry}));
      assert.ok(geometry.left >= 12 && geometry.right >= 12, JSON.stringify({javascriptEnabled, width, geometry}));
      assert.ok(geometry.titleLeft >= 12 && geometry.titleRight >= 12, JSON.stringify({javascriptEnabled, width, geometry}));
    }
    for (const [summary] of disclosures) {
      await page.locator(summary).press('Space');
    }
    assert.equal(await page.locator('.focus-home details[open]').count(), 0);
    assert.equal(await page.evaluate(() => matchMedia('(scripting: enabled)').matches), javascriptEnabled);
    await context.close();
  }
  console.log('Homepage resize passed in JavaScript and no-JavaScript modes.');
} finally {
  await browser.close();
  await new Promise(resolveClose => server.close(resolveClose));
}
