#!/usr/bin/env node
import { chromium } from 'playwright-core';
import { createServer } from 'node:http';
import { createReadStream, existsSync, readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { mkdir, stat, writeFile } from 'node:fs/promises';
import { extname, resolve, sep } from 'node:path';
import process from 'node:process';
import { pathToFileURL } from 'node:url';
import { inspectPortraitFrames, screenshotPlan } from './lib/visual_details.mjs';

const DEFAULT_ROUTES = [
  '/',
  '/about/',
  '/ask/',
  '/decisions/',
  '/atlas/ai-operations/ai-agent-for-sap-support/',
  '/knowledge/',
  '/labs/',
  '/labs/enterprise-context/sales-processes/control-plane/',
  '/labs/ai-ready/engineering-course/foundations/',
  '/labs/enterprise-assurance/',
  '/labs/business-ai/cases/',
  '/frameworks/',
  '/search/?q=Who+should+approve+a+refund%3F',
  '/machine/',
  '/products/',
  '/atlas/diagnostics/sap-idoc-diagnostics/',
  '/atlas/maps/procure-to-pay-map/',
  '/atlas/diagnostics/',
  '/skill-hub/ai-assisted-analysis/ai-agent-authority-design-working-skill/',
  '/datasets/view/ai-business-signals/aibs-004/',
  '/services/',
];

const VIEWPORTS = [
  { name: 'desktop', width: 1440, height: 1000, isMobile: false },
  { name: 'mobile', width: 390, height: 844, isMobile: true },
];

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.gif': 'image/gif',
  '.ico': 'image/x-icon',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
};

function parseArgs(argv) {
  const out = {
    siteDir: '_site',
    outputDir: 'reports/visual-smoke',
    routes: DEFAULT_ROUTES,
    changedFrom: '',
  };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--site-dir') out.siteDir = argv[++i];
    else if (arg === '--output-dir') out.outputDir = argv[++i];
    else if (arg === '--routes') out.routes = argv[++i].split(',').map((v) => v.trim()).filter(Boolean);
    else if (arg === '--local-only') out.localOnly = true;
    else if (arg === '--changed-from') out.changedFrom = argv[++i] || '';
  }
  return out;
}

function routeFromSourcePath(sourcePath) {
  if (!/\.(?:md|markdown|html)$/i.test(sourcePath)) return null;
  // Jekyll collection sources are published pages when they declare a permalink.
  const isPublishedCollection = /^_(?:radar|notes|blog|news|glossary)\//.test(sourcePath);
  if (!isPublishedCollection && /^(?:_|\.github\/|docs\/|scripts\/|tests\/|reports\/|config\/|assets\/)/.test(sourcePath)) return null;
  if (!existsSync(sourcePath)) return null;

  const content = readFileSync(sourcePath, 'utf8');
  const frontmatter = content.match(/^---\s*\n([\s\S]*?)\n---\s*\n/);
  if (frontmatter) {
    const permalink = frontmatter[1].match(/^permalink:\s*["']?([^"'\n]+)["']?\s*$/m);
    if (permalink?.[1]?.startsWith('/')) return permalink[1].trim();
  }

  const normalized = sourcePath.replace(/\\/g, '/');
  const parts = normalized.split('/');
  const filename = parts.pop();
  if (!filename || /^(?:404|sitemap|feed|robots)/i.test(filename)) return null;
  const stem = filename.replace(/\.(?:md|markdown|html)$/i, '');
  if (stem === 'index') return `/${parts.join('/')}${parts.length ? '/' : ''}`;
  return `/${[...parts, stem].join('/')}/`;
}

function discoverChangedRoutes(baseRef, siteDir) {
  if (!baseRef || /^0+$/.test(baseRef)) return [];
  let files = [];
  try {
    const output = execFileSync('git', ['diff', '--name-only', `${baseRef}...HEAD`], { encoding: 'utf8' });
    files = output.split(/\r?\n/).map((value) => value.trim()).filter(Boolean);
  } catch (error) {
    console.warn(`Could not resolve changed routes from ${baseRef}: ${error.message}`);
    return [];
  }

  const routes = [];
  for (const sourcePath of files) {
    const route = routeFromSourcePath(sourcePath);
    if (!route || routes.includes(route)) continue;
    const builtPath = safePath(siteDir, route);
    if (builtPath && existsSync(builtPath)) routes.push(route);
  }
  return routes.slice(0, 8);
}

function slugifyRoute(route) {
  if (route === '/') return 'home';
  return route.replace(/^\/+|\/+$/g, '').replace(/[^a-zA-Z0-9._-]+/g, '__') || 'page';
}

function safePath(siteDir, urlPath) {
  let decoded;
  try {
    decoded = decodeURIComponent(urlPath.split('?')[0].split('#')[0]);
  } catch {
    return null;
  }
  let relative = decoded.replace(/^\/+/, '');
  if (!relative || relative.endsWith('/')) relative += 'index.html';
  const root = resolve(siteDir);
  const candidate = resolve(root, relative);
  if (candidate !== root && !candidate.startsWith(`${root}${sep}`)) return null;
  return candidate;
}

async function startStaticServer(siteDir) {
  const server = createServer(async (req, res) => {
    const requestUrl = new URL(req.url || '/', 'http://127.0.0.1');
    let filePath = safePath(siteDir, requestUrl.pathname);
    if (!filePath) {
      res.writeHead(400).end('Bad request');
      return;
    }

    try {
      let info = await stat(filePath);
      if (info.isDirectory()) {
        filePath = resolve(filePath, 'index.html');
        info = await stat(filePath);
      }
      if (!info.isFile()) throw new Error('not a file');
      const contentType = MIME_TYPES[extname(filePath).toLowerCase()] || 'application/octet-stream';
      res.writeHead(200, { 'Content-Type': contentType, 'Cache-Control': 'no-store' });
      if (req.method === 'HEAD') res.end();
      else createReadStream(filePath).pipe(res);
    } catch {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' }).end('Not found');
    }
  });

  await new Promise((resolveReady, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', resolveReady);
  });
  const address = server.address();
  return { server, baseUrl: `http://127.0.0.1:${address.port}` };
}

async function launchBrowser() {
  const launchOptions = {
    headless: true,
    args: ['--disable-dev-shm-usage', '--no-sandbox'],
  };
  try {
    return await chromium.launch({ ...launchOptions, channel: 'chrome' });
  } catch (channelError) {
    const candidates = [
      process.env.CHROME_BIN,
      '/usr/bin/google-chrome',
      '/usr/bin/google-chrome-stable',
      '/usr/bin/chromium',
      '/usr/bin/chromium-browser',
    ].filter(Boolean);
    for (const executablePath of candidates) {
      if (!existsSync(executablePath)) continue;
      try {
        return await chromium.launch({ ...launchOptions, executablePath });
      } catch {
        // Try the next installed browser path.
      }
    }
    throw new Error(`Could not launch an installed Chrome/Chromium browser. First error: ${channelError.message}`);
  }
}

function buildFailureSummary(result) {
  const failures = [];
  if (result.status >= 400) failures.push(`HTTP ${result.status}`);
  if (result.pageErrors.length) failures.push(`${result.pageErrors.length} page error(s)`);
  if (result.audit.rootOverflow > 2) failures.push(`page overflows viewport by ${result.audit.rootOverflow}px`);
  if (result.audit.missingStyles?.length) failures.push('missing stylesheets ' + result.audit.missingStyles.join(', '));
  if (result.audit.homeError) failures.push(result.audit.homeError);
  if (result.audit.brokenImages.length) failures.push(`${result.audit.brokenImages.length} broken image(s)`);
  if (result.audit.frameCornerMismatches.length) failures.push(`${result.audit.frameCornerMismatches.length} mismatched portrait corner(s)`);
  if (result.audit.smallReadingControls?.length) failures.push('reading controls below the 44px target');
  if (result.audit.crowdedProcessSteps.length) failures.push(`${result.audit.crowdedProcessSteps.length} crowded process step(s)`);
  if (result.audit.hugeTextBlocks.length) failures.push(`${result.audit.hugeTextBlocks.length} huge text block(s)`);
  if (result.audit.interactiveOverlaps.length) failures.push(`${result.audit.interactiveOverlaps.length} overlapping interactive pair(s)`);
  return failures;
}

function homeGeometry() {
  const home = document.querySelector('.focus-home');
  const portrait = home?.querySelector('.home-profile__portrait');
  if (!home || !portrait) return 'missing homepage profile';
  const box = home.getBoundingClientRect();
  const photo = portrait.getBoundingClientRect();
  const gutter = Math.min(box.left, document.documentElement.clientWidth - box.right);
  if (gutter < 12) return 'homepage lost its reading margins';
  if (photo.height < 60 || photo.height > 160 || photo.width > 190) return 'unexpected portrait size';
  return '';
}

async function checkStyleRecovery(context, baseUrl) {
  const page = await context.newPage();
  const attempts = [];
  try {
    await page.route('**/assets/site-focus.css*', route => {
      attempts.push(route.request().url());
      return attempts.length === 1 ? route.abort('failed') : route.continue();
    });
    await page.goto(baseUrl + '/', { waitUntil: 'domcontentloaded', timeout: 20000 });
    await page.waitForFunction(() => document.querySelector('link[href*="site-focus.css"]')?.sheet != null, null, { timeout: 5000 });
    if (attempts.length !== 2 || !attempts[1].includes('retry=1')) throw Error('expected one stylesheet retry');
    const recovered = await page.evaluate(homeGeometry);
    if (recovered) throw Error(recovered);
    // Also exercise the base layout in a persistent route stylesheet outage.
    await page.evaluate(() => { document.querySelector('link[href*="site-focus.css"]').disabled = true; });
    const fallback = await page.evaluate(homeGeometry);
    if (fallback) throw Error(fallback);
  } finally { await page.close(); }
}

async function auditPage(page, viewport) {
  const audit = await page.evaluate(({ viewportWidth, viewportHeight }) => {
    const hiddenByClosedDetails = (el) => {
      let details = el.closest('details:not([open])');
      while (details) {
        const summary = [...details.children].find((child) => child.tagName === 'SUMMARY');
        if (!summary || (el !== summary && !summary.contains(el))) return true;
        details = details.parentElement?.closest('details:not([open])') || null;
      }
      return false;
    };

    const isVisible = (el) => {
      if (el.closest('[hidden]') || hiddenByClosedDetails(el)) return false;
      const style = window.getComputedStyle(el);
      const rect = el.getBoundingClientRect();
      return style.display !== 'none' && style.visibility !== 'hidden' && Number.parseFloat(style.opacity || '1') > 0.01 && rect.width > 1 && rect.height > 1;
    };

    const label = (el) => {
      const id = el.id ? `#${el.id}` : '';
      const classes = [...el.classList].slice(0, 2).map((name) => `.${name}`).join('');
      const text = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 90);
      return `${el.tagName.toLowerCase()}${id}${classes}${text ? ` :: ${text}` : ''}`;
    };

    const root = document.documentElement;
    const rootOverflow = Math.max(0, Math.round(root.scrollWidth - root.clientWidth));

    const brokenImages = [...document.images]
      .filter((img) => isVisible(img) && img.complete && img.naturalWidth === 0)
      .slice(0, 20)
      .map((img) => ({ src: img.currentSrc || img.src, label: label(img) }));

    const textNodes = [...document.querySelectorAll('p, li, td, th, blockquote, dd, dt, figcaption')]
      .filter(isVisible);

    const hugeTextBlocks = textNodes
      .map((el) => ({
        el,
        textLength: (el.textContent || '').trim().length,
        rect: el.getBoundingClientRect(),
      }))
      .filter(({ textLength, rect }) => textLength > 1600 && rect.height > Math.max(420, viewportHeight * 0.55))
      .slice(0, 12)
      .map(({ el, textLength, rect }) => ({
        label: label(el),
        textLength,
        height: Math.round(rect.height),
      }));

    const clippedText = textNodes
      .filter((el) => {
        const style = window.getComputedStyle(el);
        const textLength = (el.textContent || '').trim().length;
        const hidesOverflow = ['hidden', 'clip'].includes(style.overflowX);
        const intentionalEllipsis = style.textOverflow === 'ellipsis';
        return textLength > 30 && hidesOverflow && !intentionalEllipsis && el.scrollWidth > el.clientWidth + 4;
      })
      .slice(0, 20)
      .map((el) => ({ label: label(el), hiddenPixels: Math.round(el.scrollWidth - el.clientWidth) }));

    const tinyText = textNodes
      .filter((el) => Number.parseFloat(window.getComputedStyle(el).fontSize) < 9.5 && (el.textContent || '').trim().length > 0)
      .slice(0, 20)
      .map((el) => ({ label: label(el), fontSize: window.getComputedStyle(el).fontSize }));

    // A five-column map can fit the page while leaving only one word per line.
    const crowdedProcessSteps = [...document.querySelectorAll('.atlas-process-map__steps > li')]
      .filter(isVisible)
      .filter((step) => {
        const evidence = step.querySelector('small');
        const previous = step.previousElementSibling;
        return step.scrollWidth > step.clientWidth + 2 ||
          (previous && previous.getBoundingClientRect().bottom > step.getBoundingClientRect().top + 1) ||
          (evidence && evidence.getBoundingClientRect().width < Math.min(200, step.clientWidth * 0.65));
      })
      .map(label);

    const rawMarkdownSignals = [];
    const prose = [];
    const textWalker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let node = textWalker.nextNode(); node; node = textWalker.nextNode()) {
      const parent = node.parentElement;
      if (parent && !parent.closest('pre, code, samp, textarea, script, style, template') && isVisible(parent)) {
        prose.push(node.textContent);
      }
    }
    // Liquid directories can emit thousands of blank lines. Check one trimmed line at a time
    // so whitespace in a marker cannot backtrack through the entire directory.
    const lines = prose.join('\n').split('\n').map((line) => line.trim());
    if (lines.some((line) => /^\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?$/.test(line))) rawMarkdownSignals.push('table delimiter row visible');
    if (lines.some((line) => /^(?:```+|~~~+)/.test(line))) rawMarkdownSignals.push('fenced-code marker visible');

    const interactive = [...document.querySelectorAll('a[href], button, input:not([type="hidden"]), select, textarea, summary')]
      .filter(isVisible)
      .map((el) => ({
        el,
        rects: [...el.getClientRects()].filter((rect) => rect.width > 3 && rect.height > 3),
        label: label(el),
      }))
      .filter(({ rects }) => rects.length)
      .slice(0, 180);

    const interactiveOverlaps = [];
    for (let i = 0; i < interactive.length; i += 1) {
      for (let j = i + 1; j < interactive.length; j += 1) {
        const a = interactive[i];
        const b = interactive[j];
        if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
        let largestRatio = 0;
        for (const aRect of a.rects) {
          for (const bRect of b.rects) {
            const overlapWidth = Math.max(0, Math.min(aRect.right, bRect.right) - Math.max(aRect.left, bRect.left));
            const overlapHeight = Math.max(0, Math.min(aRect.bottom, bRect.bottom) - Math.max(aRect.top, bRect.top));
            const minArea = Math.min(aRect.width * aRect.height, bRect.width * bRect.height);
            if (minArea > 0) largestRatio = Math.max(largestRatio, overlapWidth * overlapHeight / minArea);
          }
        }
        if (largestRatio >= 0.45) {
          interactiveOverlaps.push({ a: a.label, b: b.label, ratio: Number(largestRatio.toFixed(2)) });
          if (interactiveOverlaps.length >= 20) break;
        }
      }
      if (interactiveOverlaps.length >= 20) break;
    }

    return {
      viewportWidth,
      viewportHeight,
      missingStyles: [...document.querySelectorAll('link[rel="stylesheet"]')]
        .filter(link => new URL(link.href).origin === location.origin && !link.disabled && !link.sheet)
        .map(link => new URL(link.href).pathname),
      documentWidth: root.scrollWidth,
      documentHeight: root.scrollHeight,
      rootOverflow,
      smallReadingControls: [...document.querySelectorAll('[data-path-target], .search-canvas__filters button, .search-canvas__form button')]
        .filter(isVisible).filter(el => el.getBoundingClientRect().height < 44).map(label),
      crowdedProcessSteps,
      brokenImages,
      hugeTextBlocks,
      clippedText,
      tinyText,
      rawMarkdownSignals,
      interactiveOverlaps,
      h1Count: document.querySelectorAll('h1').length,
    };
  }, { viewportWidth: viewport.width, viewportHeight: viewport.height });
  return { ...audit, frameCornerMismatches: await page.evaluate(inspectPortraitFrames) };
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const siteDir = resolve(args.siteDir);
  const outputDir = resolve(args.outputDir);
  await mkdir(outputDir, { recursive: true });
  const changedRoutes = discoverChangedRoutes(args.changedFrom, siteDir);
  args.routes = [...new Set([...args.routes, ...changedRoutes])];

  const { server, baseUrl } = await startStaticServer(siteDir);
  let browser;
  const report = {
    generatedAt: new Date().toISOString(),
    siteDir,
    routes: args.routes,
    changedFrom: args.changedFrom,
    changedRoutes,
    viewports: VIEWPORTS,
    results: [],
  };

  try {
    browser = await launchBrowser();
    for (const viewport of VIEWPORTS) {
      const viewportDir = resolve(outputDir, viewport.name);
      await mkdir(viewportDir, { recursive: true });
      const context = await browser.newContext({
        viewport: { width: viewport.width, height: viewport.height },
        deviceScaleFactor: 1,
        isMobile: viewport.isMobile,
        hasTouch: viewport.isMobile,
        locale: 'en-US',
      });

      if (args.localOnly) {
        await context.route('**/*', request => new URL(request.request().url()).origin === baseUrl
          ? request.continue() : request.abort());
      }
      for (const route of args.routes) {
        const page = await context.newPage();
        const pageErrors = [];
        const consoleErrors = [];
        page.on('pageerror', (error) => pageErrors.push(error.message));
        page.on('console', (message) => {
          if (message.type() === 'error') consoleErrors.push(message.text());
        });

        let status = 0;
        let screenshot = '';
        const screenshots = [];
        let audit = {
          rootOverflow: 0,
          brokenImages: [],
          frameCornerMismatches: [],
          hugeTextBlocks: [],
          crowdedProcessSteps: [],
          clippedText: [],
          tinyText: [],
          rawMarkdownSignals: [],
          interactiveOverlaps: [],
          h1Count: 0,
        };
        let navigationError = '';

        try {
          await page.emulateMedia({ reducedMotion: 'reduce' });
          const response = await page.goto(`${baseUrl}${route}`, { waitUntil: 'domcontentloaded', timeout: 20_000 });
          status = response?.status() || 0;
          await page.addStyleTag({ content: '*,*::before,*::after{animation-duration:.001s!important;animation-delay:0s!important;transition-duration:.001s!important;scroll-behavior:auto!important}' });
          await page.evaluate(async () => { if (document.fonts?.ready) await document.fonts.ready; });
          await page.waitForTimeout(300);
          if (route === '/search/?q=Who+should+approve+a+refund%3F') {
            await page.waitForSelector('#passage-source[href="/labs/solution-architecture-bytes/returns-and-repair/#architecture"]', { timeout: 3000 });
          }
          audit = await auditPage(page, viewport);
          if (route === '/') {
            audit.homeError = await page.evaluate(homeGeometry);
            await checkStyleRecovery(context, baseUrl);
          }
          screenshot = `${viewport.name}/${slugifyRoute(route)}.png`;
          const plan = screenshotPlan(screenshot, audit.documentHeight, viewport.height);
          console.log(`Capturing ${viewport.name} ${route} (${audit.documentHeight}px, ${plan.length} image(s))`);
          for (const shot of plan) {
            if (!shot.fullPage) {
              await page.evaluate(top => window.scrollTo(0, top), shot.top);
            }
            const options = { path: resolve(outputDir, shot.path), animations: 'disabled', timeout: 20000 };
            try {
              await page.screenshot({ ...options, fullPage: shot.fullPage });
            } catch (error) {
              if (!shot.fullPage) throw error;
              consoleErrors.push(`Full-page screenshot failed: ${error.message}`);
              await page.screenshot({ ...options, fullPage: false });
            }
            screenshots.push(shot.path);
          }
          // Check reflow after capturing the standard mobile screenshots.
          if (viewport.isMobile) {
            await page.setViewportSize({ width: 320, height: viewport.height });
            audit.narrowOverflow = await page.evaluate(() => {
              const root = document.documentElement;
              return root.scrollWidth - root.clientWidth;
            });
            if (audit.narrowOverflow > 2) throw Error('page overflows at 320px by ' + audit.narrowOverflow + 'px');
            if (route === '/') audit.homeError ||= await page.evaluate(homeGeometry);
          }
        } catch (error) {
          navigationError = error.message;
          pageErrors.push(error.message);
        }

        const result = {
          route,
          viewport: viewport.name,
          status,
          screenshot,
          screenshots,
          navigationError,
          pageErrors,
          consoleErrors: consoleErrors.slice(0, 20),
          audit,
        };
        result.failures = buildFailureSummary(result);
        if (audit.rawMarkdownSignals?.length) result.failures.push(...audit.rawMarkdownSignals);
        if (audit.h1Count === 0 && status > 0 && status < 400) result.failures.push('no H1 found');
        report.results.push(result);
        await page.close();
      }
      await context.close();
    }
  } finally {
    if (browser) await browser.close();
    await new Promise((resolveClosed) => server.close(resolveClosed));
  }

  const failures = report.results.flatMap((result) => result.failures.map((failure) => ({
    route: result.route,
    viewport: result.viewport,
    failure,
  })));
  report.summary = {
    checked: report.results.length,
    failedChecks: failures.length,
    warningCounts: {
      clippedText: report.results.reduce((sum, result) => sum + (result.audit.clippedText?.length || 0), 0),
      tinyText: report.results.reduce((sum, result) => sum + (result.audit.tinyText?.length || 0), 0),
      consoleErrors: report.results.reduce((sum, result) => sum + result.consoleErrors.length, 0),
    },
  };

  await writeFile(resolve(outputDir, 'report.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
  const md = [
    '# Visual smoke test',
    '',
    `Checked ${report.summary.checked} route/viewport combinations.`,
    `Failures: ${report.summary.failedChecks}.`,
    '',
    ...(failures.length
      ? ['## Failures', '', ...failures.map((item) => `- \`${item.viewport}\` \`${item.route}\`: ${item.failure}`)]
      : ['No blocking visual-layout failures detected.']),
    '',
    `Warnings: clipped text ${report.summary.warningCounts.clippedText}, tiny text ${report.summary.warningCounts.tinyText}, console errors ${report.summary.warningCounts.consoleErrors}.`,
    '',
  ].join('\n');
  await writeFile(resolve(outputDir, 'report.md'), md, 'utf8');

  console.log(md.trim());
  if (failures.length) process.exitCode = 1;
}

export { launchBrowser, startStaticServer };

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main().catch((error) => {
  console.error(`Visual smoke test could not run: ${error.stack || error.message}`);
  process.exitCode = 2;
});