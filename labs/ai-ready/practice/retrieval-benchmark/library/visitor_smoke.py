"""Run the four smoke queries in the real rendered visitor UI (optional Playwright)."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlencode

from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('search_url', help='URL of the built /search/ route')
    parser.add_argument('--chrome', help='optional path to an installed Chrome executable')
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name('cases.json').read_text())['cases']
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=args.chrome)
        page = browser.new_page()
        for case in cases:
            if case['id'] not in ('idoc', 'process', 'compact', 'bike'):
                continue
            response = page.goto(args.search_url + '?' + urlencode({'q': case['question']}), wait_until='domcontentloaded')
            if not response or not response.ok:
                raise RuntimeError('Search route did not load')
            status = page.locator('#search-status').inner_text()
            rows = page.locator('#search-results a')
            print(json.dumps({'id': case['id'], 'status': status, 'count': rows.count(),
                              'top': rows.first.get_attribute('href') if rows.count() else None,
                              'draft_research_listed': bool(rows.locator('xpath=self::a[@href="/research/executable-knowledge-architecture/"]').count())}))
        browser.close()


if __name__ == '__main__':
    main()
