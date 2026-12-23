# Chico’s Oven

A menu and photo guide for the family bakery on 83rd Street in South Chicago. Visitors can browse Quantum Donuts™, pizza and bolillos, read the Perez family story, call the shop and sign up for updates.

[GitHub Pages](https://maxp2027.github.io/chicos-oven/) · [Business website](https://chicosoven.com/) · [Mobile preview](.github/previews/mobile.png) · [Menu preview](.github/previews/menu.png)

![The Chico’s Oven homepage with a chocolate glazed donut and illustrated menu shortcuts](.github/previews/desktop.png)

## How it works

Flask and Jinja render eight public routes. The exporter renders the same routes into `docs/` for GitHub Pages, converting local paths to relative URLs so the site works under `/chicos-oven/`. CSS, fonts and photos are local. JavaScript adds the navigation disclosure, manual donut controls and photo viewer. Direct links still work without it.

This site needs no database, API keys, account system, environment file or migrations. It sends no form submissions and processes no payments. It links to the bakery’s external services. Node.js is only used for browser tests.

## Run locally

Use Python 3.12 or later. From the repository root in PowerShell run

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r bakery/requirements.txt
.\.venv\Scripts\python.exe -m flask --app bakery.app run
```

Open [localhost on port 5000](http://127.0.0.1:5000). On macOS or Linux, use `python3 -m venv .venv` and replace the Windows Python path with `.venv/bin/python`. The checked-in VS Code launch profile uses port 5001.

## Maintain the bakery information

- Edit [content.py](bakery/content.py) for the phone number, address, menu, prices, service links and flavor descriptions. Check service prices against [Slice](https://slicelife.com/restaurants/il/chicago/60617/chico-s-oven/menu) and the shop before each release.
- The renovation notice reflects the [December announcement](https://www.foodyas.com/US/Chicago/102572875455044/Chicos-Oven) and the [bakery’s website](https://chicosoven.com/). When the owner confirms reopening, review hours, prices and ordering availability. Set `RENOVATING = False`, then rebuild. Until verified hours are available the site directs people to call.
- To add or rename a flavor, update the matching photos, gallery and featured selection. See the [image notes](bakery/static/images/README.md). The family account is documented in [WTTW’s interview](https://news.wttw.com/2021/12/11/chico-s-oven-brings-bolillo-back-bush).
- Keep the allergy note in [components.html](bakery/templates/components.html) current with the kitchen. The privacy and terms summaries link to the business policies. Have the owner review these and any updated partner terms before changing the business domain.

## Build and test

The following checks match the GitHub workflow. Install Node.js 24 for the browser suite.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe build_preview.py
npm ci --ignore-scripts
npx playwright install chromium
$env:PYTHON = (Resolve-Path .venv/Scripts/python.exe).Path
npm test
```

The optional `PYTHON` environment variable selects the interpreter for the test server. On Linux use `PYTHON=.venv/bin/python npm test`. Playwright serves the export on 127.0.0.1 port 5194 and closes it afterward. It tests mobile and desktop Chromium, navigation with scripts off, keyboard use, contact links, deep links, image decoding and automated accessibility rules. It never places a test order.

For manual review, open [the exported homepage](docs/index.html) locally in a browser or run `.\.venv\Scripts\python.exe tests/serve.py 5194`. Try the menu at 375 px, use Tab and Escape in the gallery and check external links without submitting forms.

## Publish and roll back

1. Edit the source in `bakery/`, rebuild, then commit the source and matching `docs/` output. Review the generated diff for stale files after removing assets.
2. Push a feature branch and open a pull request. [GitHub Actions](.github/workflows/check.yml) checks the Python suite, the generated site and browser tests with read-only repository permissions.
3. For the existing GitHub Pages setup, confirm the publishing source is `main` and `/docs`. After approval and merge, check the Pages build, homepage, menu anchors, gallery, phone and signup links. The business domain is separately hosted. There is no DNS change or domain deployment in this workflow.
4. To roll back, revert the merge through a new pull request. Restore source and export together, run the checks again and verify the Pages build after merging.

See [the release plan](REDESIGN.md) for the implementation sequence and [the code map](bakery/README.md) for editing details.
