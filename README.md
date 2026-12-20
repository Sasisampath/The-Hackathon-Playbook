# The Hackathon Playbook

A free, mobile-first resource by **productwithsasi** for students, developers, designers and first-time hackathon participants. Inspired by Argha Paul's public account of winning Make it Count Bengaluru with TabTrace.

## Local preview

Open `index.html` in a browser, or use a local static HTTP server (recommended for testing clipboard and persistence):

```sh
python3 -m http.server 8000
```

Visit http://localhost:8000/. No npm install, API keys, backend, account or build step is required.

## Deploy to Vercel

Import `Sasisampath/The-Hackathon-Playbook` in Vercel, use the default repository root and the **Other** framework preset. The included `vercel.json` sets empty build/install commands and root output (`.`); the homepage is `index.html`. Deploy the `main` branch. For GitHub Pages, select main / root; included `.nojekyll` prevents Jekyll processing.

**Live site:** https://the-hackathon-playbook.vercel.app/ — the GitHub-triggered Vercel deployment was verified in a browser. The canonical and Open Graph URL use this production domain; update them in the template if the domain changes. The social preview image points to this public repository’s cover asset.

## Edit content

- `src/index.template.html`: editorial content and structure.
- `resources.json`: central editable resource data, with names, categories, descriptions, requirements, verified GitHub facts, licences, maintenance and stars snapshots.
- `master-prompt.txt`: exact prompt downloaded and displayed to users.
- `styles.css` / `app.js`: the visual style and interactions.
- `assets/`: the creator photo reused from the reference project, green favicon, custom social preview.
- `index.html`: committed static output. Rebuild after editing the template, prompt, or data via `python3 build.py`.

Filter and checklist logic is browser-side; no telemetry. Browser storage is best-effort. Clipboard API uses a legacy copy and visible manual selection fallback.

## Evidence and QA

- [Repository verification](docs/VERIFICATION.md)
- [Testing report](docs/QA.md)
- [Open Graph cover](assets/cover.png)
- [Browser QA script](tests/browser_test.py) (requires Chromium; multi-viewport local QA was blocked; live desktop verification is recorded in QA).

Always review reuse conditions and hackathon rules separately. The resource list and proposed 85/15 framework are independently curated, not attributed to the winner or event organisers.
