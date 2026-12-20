# Quality and testing report

Checked 20 December 2026.

## Executed checks

| Check | Result |
| --- | --- |
| No-build static HTTP server: homepage, CSS, JS, prompt, profile image, favicon and cover | All seven returned HTTP 200 |
| Static homepage generation and matching Markdown prompt | Pass |
| 12 verified resources, 6 filter counts and 21 checklist tasks | Pass |
| All local asset references / navigation anchors exist, IDs unique | Pass |
| JS syntax | Pass |
| Prompt copy logic for both buttons, Markdown exactness, legacy and manual fallback | Pass in mocked DOM |
| Expand / collapse | Pass in mocked DOM |
| Category filters | Pass in mocked DOM |
| Checklist percentage, phase count, persistence, full completion and reset | Pass in mocked DOM |
| Storage-unavailable and clipboard-unavailable handling | Pass in mocked DOM |
| Configuration static output at root, no build | Pass |
| Common credential-pattern scan | Pass (not a full security audit) |

## Browser tests pending

A Playwright Chromium browser test covering 375, 390, 430, 768, 1024 and 1440 pixels, real clipboard and download, scroll sticky behavior, console, images and persistence is provided in `tests/browser_test.py`. It could not be executed: the local Chromium launcher could not locate its browser binary, the connected browser timed out and the remote browser could not reach the local preview. No desktop/mobile screenshots, measured performance or actual Instagram in-app browser result are claimed.

To run on a computer with Playwright, Pillow and Chromium installed:

```sh
python3 -m http.server 8765
# in another terminal:
CHROMIUM=/path/to/chromium python3 tests/browser_test.py
```

The script saves desktop/mobile screenshots under docs. For the executed checks:

```sh
python3 tests/static_test.py
node tests/interaction_test.cjs
```

## Accessibility and external links

Screen-reader labels, focus-visible outlines, semantic landmarks, readable font sizing, 44px minimum primary touch targets, responsive CSS and reduced-motion rules are implemented. Full screen-reader, live browser contrast/audit and Instagram mobile-device QA remain outstanding. Dark green #087643 is used for white button text; #14AE5D is retained as the decorative/progress accent. The creator's social URLs are exactly those supplied and match the reference link; their redirect destinations were not independently authenticated.

## Deployment

A root index.html, no-build vercel.json, relative assets and .nojekyll are provided. Local HTTP success does not certify the live Vercel project. Import the GitHub repository as an Other/static site and open the deployed root URL.
