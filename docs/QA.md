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

## Live Vercel browser verification

The GitHub-triggered Vercel deployment reported success. The production homepage loaded at https://the-hackathon-playbook.vercel.app/ in a desktop Chromium browser with a CSS viewport of 1363 × 936. The desktop screenshot was captured and delivered separately. These live checks passed:

- The complete homepage, 12 resource cards, 21 checkboxes and both reused profile images loaded.
- The navbar was sticky and the observed desktop page had no horizontal overflow.
- The Copy Prompt button showed the confirmation and the browser clipboard exactly matched all 2,528 characters of the prompt.
- Expand/collapse and manual copy worked, including exact manual text.
- All six category filters returned the expected counts: 12, 2, 2, 3, 2, 3.
- Checking two tasks showed 10%; the two checked tasks survived a reload; reset restored 0%.
- The live prompt TXT URL opened and displayed the full prompt. An automated download-event wait timed out; a Content-Disposition attachment header is now configured for that path, but the browser download event has not been independently verified.
- Observed console errors originated from the browser extension; no application errors were observed in the retrieved logs.

## Remaining browser/device QA

A Playwright Chromium test covers 375, 390, 430, 768, 1024 and 1440 pixels, real clipboard and download, sticky behavior, console, images and persistence. The local Chromium launcher could not locate its browser binary, the connected browser timed out, and the remote browser could not reach the local preview. Live desktop testing succeeded after deployment, but actual narrow-width/mobile screenshots, measured performance and Instagram's in-app browser testing are still pending.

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

A root index.html, no-build vercel.json, relative assets and .nojekyll are provided. The initial GitHub-triggered Vercel deployment succeeded and the production homepage loaded. Root output and explicit static configuration avoid the missing-homepage error.
