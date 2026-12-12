#!/usr/bin/env node
import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { stat } from 'node:fs/promises';
import { extname, resolve, sep } from 'node:path';
import { pathToFileURL } from 'node:url';
import process from 'node:process';

const playwrightModule = process.env.DDD_PLAYWRIGHT_MODULE;
const { chromium } = playwrightModule
  ? await import(pathToFileURL(resolve(playwrightModule)).href)
  : await import('playwright-core');

const args = process.argv.slice(2);
const siteIndex = args.indexOf('--site-dir');
const siteDir = resolve(siteIndex >= 0 ? args[siteIndex + 1] : '_site');
const route = '/ddd/decision-canvas/';
const storageKey = 'ddd-acting-systems-decision-canvas-v03';
const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
};

function serveBuiltSite() {
  const server = createServer(async (req, res) => {
    const requestPath = decodeURIComponent(new URL(req.url || '/', 'http://localhost').pathname);
    const relativePath = requestPath.replace(/^\/+/, '') + (requestPath.endsWith('/') ? 'index.html' : '');
    const filePath = resolve(siteDir, relativePath);
    if (filePath !== siteDir && !filePath.startsWith(`${siteDir}${sep}`)) {
      res.writeHead(400).end('Bad request');
      return;
    }
    try {
      const info = await stat(filePath);
      if (!info.isFile()) throw new Error('Not a file');
      res.writeHead(200, {
        'Content-Type': mimeTypes[extname(filePath).toLowerCase()] || 'application/octet-stream',
        'Cache-Control': 'no-store',
      });
      createReadStream(filePath).pipe(res);
    } catch {
      res.writeHead(404).end('Not found');
    }
  });

  return new Promise((resolveReady, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', () => {
      const address = server.address();
      resolveReady({ server, baseUrl: `http://127.0.0.1:${address.port}` });
    });
  });
}

async function launchBrowser() {
  const options = { headless: true, args: ['--disable-dev-shm-usage', '--no-sandbox'] };
  try {
    return await chromium.launch({ ...options, channel: 'chrome' });
  } catch (error) {
    throw new Error(`Could not launch installed Chrome/Chromium: ${error.message}`);
  }
}

async function makeContext(browser, baseUrl, { clipboardFails = false } = {}) {
  const context = await browser.newContext();
  await context.addInitScript(({ fails }) => {
    Object.defineProperty(navigator, 'clipboard', {
      configurable: true,
      value: {
        writeText: async (value) => {
          if (fails) throw new DOMException('Clipboard denied', 'NotAllowedError');
          window.__decisionCanvasClipboard = value;
        },
      },
    });
  }, { fails: clipboardFails });
  const page = await context.newPage();
  await page.goto(`${baseUrl}${route}`);
  return { context, page };
}

async function storedDecisionId(page) {
  return page.evaluate((key) => {
    const saved = localStorage.getItem(key);
    return saved ? JSON.parse(saved).decision_id : null;
  }, storageKey);
}

async function assert(condition, message) {
  if (!condition) throw new Error(message);
}

const { server, baseUrl } = await serveBuiltSite();
let browser;
try {
  browser = await launchBrowser();

  {
    const { context, page: pageA } = await makeContext(browser, baseUrl);
    const pageB = await context.newPage();
    await pageA.locator('#decision_id').fill('old-draft');
    await pageB.goto(`${baseUrl}${route}`);
    await pageB.locator('#decision_id').fill('newer-draft');
    await pageA.bringToFront();
    await assert(await pageA.locator('#decision_id').evaluate((el) => document.activeElement === el), 'Tab A lost input focus before Copy');
    await pageA.locator('#ddd-copy-json').click();
    const copied = await pageA.evaluate(() => JSON.parse(window.__decisionCanvasClipboard));
    await assert(copied.decision_id === 'old-draft', 'Copy did not export Tab A\'s current draft');
    await assert(await storedDecisionId(pageA) === 'newer-draft', 'Copy overwrote Tab B\'s newer shared draft');
    await context.close();
  }
  console.log('PASS: stale focused draft can be copied without overwriting a newer tab draft');

  {
    const { context, page: pageA } = await makeContext(browser, baseUrl);
    const pageB = await context.newPage();
    await pageA.locator('#decision_id').fill('old-draft');
    await pageB.goto(`${baseUrl}${route}`);
    await pageB.locator('#decision_id').fill('newer-draft');
    await pageA.bringToFront();
    await pageB.bringToFront();
    await pageB.locator('#ddd-reset').click();
    await pageA.bringToFront();
    await assert(await pageA.locator('#decision_id').evaluate((el) => document.activeElement === el), 'Tab A lost input focus before Copy after Reset');
    await pageA.locator('#ddd-copy-json').click();
    await assert(await storedDecisionId(pageA) === null, 'Copy recreated the shared draft after Tab B Reset');
    await context.close();
  }
  console.log('PASS: stale focused draft copy does not undo another tab Reset');

  {
    const { context, page: pageA } = await makeContext(browser, baseUrl, { clipboardFails: true });
    const pageB = await context.newPage();
    await pageA.locator('#decision_id').fill('old-draft');
    await pageB.goto(`${baseUrl}${route}`);
    await pageB.locator('#decision_id').fill('newer-draft');
    await pageA.bringToFront();
    await assert(await pageA.locator('#decision_id').evaluate((el) => document.activeElement === el), 'Tab A lost input focus before refused Copy');
    await pageA.locator('#ddd-copy-json').click();
    await assert(await pageA.locator('#ddd-decision-status').innerText().then((text) => text.includes('Clipboard access is unavailable')), 'Clipboard refusal status was not shown');
    await assert(await storedDecisionId(pageA) === 'newer-draft', 'Clipboard refusal changed the shared draft');
    await context.close();
  }
  console.log('PASS: clipboard refusal does not change the shared draft');

  {
    const { context, page } = await makeContext(browser, baseUrl);
    await page.locator('#decision_id').fill('restart-check');
    await page.locator('#business_outcome').fill('Retain the customer promise');
    await page.locator('#decision_type').selectOption('advisory');
    await page.locator('[name="creates_business_effect"]').uncheck();
    await page.reload();
    await assert(await page.locator('#decision_id').inputValue() === 'restart-check', 'Text field did not persist after reload');
    await assert(await page.locator('#business_outcome').inputValue() === 'Retain the customer promise', 'Textarea did not persist after reload');
    await assert(await page.locator('#decision_type').inputValue() === 'advisory', 'Select did not persist after reload');
    await assert(!(await page.locator('[name="creates_business_effect"]').isChecked()), 'Checkbox did not persist after reload');
    const metadata = await page.locator('meta[name="robots"]').getAttribute('content');
    await assert(metadata === 'noindex,follow', `Page robots policy changed unexpectedly: ${metadata}`);
    await context.close();
  }
  console.log('PASS: text, textarea, select, and checkbox still persist after reload');
} finally {
  await browser?.close();
  await new Promise((resolveClose) => server.close(resolveClose));
}
