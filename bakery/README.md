# Code map

Start with the [root README](../README.md) for setup, the static build, tests and publication.

| Path | Responsibility |
| --- | --- |
| `app.py` | Read-only Flask routes, page metadata and template context |
| `content.py` | Contact details, renovation status, prices, product descriptions, press links and services |
| `templates/base.html` | Navigation, shared announcement, metadata, footer and mobile menu action |
| `templates/components.html` | Shared icons, photo markup, food allergy message and ordering links |
| `templates/artwork.html` | Donut outlines, Chicago-inspired details and bakery seal |
| `templates/home.html`, `menu.html`, `donuts.html`, `gallery.html` | Food discovery and illustrated menu |
| `templates/about.html`, `contact.html` | Family story, press, address, app links and FAQ |
| `templates/privacy.html`, `terms.html` | Site information and links to official policies |
| `static/css/style.css` | Brand tokens, layouts, mobile breakpoints, focus styles and motion preferences |
| `static/fonts/`, `static/images/` | Local assets, image credits and font licenses |
| `static/js/main.js` | Navigation, manual flavor selector, gallery dialog and sticky action visibility |
| `../build_preview.py` | Flask-to-HTML export and link validation |
| `../docs/` | Generated public site, including the static asset tree and the eight HTML documents |
| `../tests/` | Python route and link tests, loopback static server and browser scenarios |
| `../playwright.config.js`, `../package*.json` | Desktop and phone setup and pinned test tools |
| `../.github/workflows/check.yml` | Rebuild, verify and test each push and pull request |
| `../.github/previews/` | Screenshots for design review |

A new route needs a page entry in `app.py`, a template, a link and tests. Rebuild before committing so visitors using the static site see the same content as Flask users.
