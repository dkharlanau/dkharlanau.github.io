# Compare a rendered route

Use the project's native static build and a loopback server. Enter from a real link. Compare 1440, 390 and 320 CSS pixels with fonts settled. Check the same fragment after direct navigation. Use Tab and arrow keys, resize with controls open and disable JavaScript. Inspect labels, endpoints, clipping and the answer for every selected state. Never substitute an isolated widget for the article.

## Measure the reading column

Run `node tests/mobile_reading.browser.mjs _site` after building. A 320px page
can pass an overflow check while leaving only 192px for a sentence. Inspect
the paragraph, list item and open answer against both viewport edges. Apply
`--reading-gutter` once. Expect 296px of normal prose at 320px and 358px at
390px with default type. Also review 200% text and reflow after resizing.
See `docs/editorial-design-system.md` for the breakpoints and rationale.

## Compare editorial changes

Use the complete before-audit to select affected paths. Some draft research notes lack a canonical route. Locate their existing build output directly and preserve their indexing state. Wait for the destination on a redirect. Check both layouts with the same browser, fonts and blocked external requests.

For dataset pages, run `node tests/dataset_reader.browser.mjs _site`. Check the compact heading, first action, decision guidance, JSON fallback and the keyboard path to the original record. For changed directories, test an actual filter and follow a result. Compare the homepage, CV and unrelated lessons at identical widths. Report new clipping or missing targets even if the page has no horizontal scrollbar.
