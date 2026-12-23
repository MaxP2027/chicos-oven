# Chico’s Oven redesign

Visitors should be able to browse dishes, see prices, learn about the Perez family, call and sign up for reopening news from a phone. The bakery is renovating. Show no unconfirmed hours, ratings or open checkout. Keep the eight Flask routes and the static project-site URLs stable. No account, order handling, database, migration, ad tracker or secret belongs in this public brochure.

## Menu-first editorial

- Fraunces headlines with DM Sans for everyday reading.
- Warm cream #FFF7E8, cocoa #371C17 and cherry red #BC3024.
- A large, browsable donut feature, an illustrated menu strip and a family photo from 83rd Street.

## Release plan

Work in order. Each row depends on the preceding checks. The last column gives the intended change for the commit or verification checkpoint. Group related browser and release checks with the code they verify.

| Phase | Work and files | Acceptance and risk check | Intended change |
| --- | --- | --- | --- |
| 1 | Check the checkout, isolate the branch, add ignore rules and a CI baseline in .github/workflows | Clean baseline and eight routes, read-only CI | Set up reproducible bakery checks |
| 2 | Collect bakery facts, menu sections and prices in bakery/content.py | Compare to owner and ordering pages, no customer data | Put the menu and shop details in one place |
| 3 | Review the public access boundary in bakery/app.py | No account flows needed, debug off by default | Keep local debugging opt-in |
| 4 | Connect content to Flask and validate it in tests | Reject incomplete menu entries and unsafe partner URLs | Check what goes into the public menu |
| 5 | Rebuild base.html and the eight page templates | Flask returns one heading per page, preserve route names and no-script links | Replace the draft pages with a complete bakery site |
| 6 | Add responsive styles, local fonts and photos in bakery/static | Primary action at 375px, explicit image sizes, AA colors and focus | Give the site its neighborhood bakery look |
| 7 | Connect navigation, phone, signup and partners in templates and js/main.js | Check link destinations and keyboard fallbacks. No hosted form data here | Connect visitors to bakery services |
| 8 | Add interactive flavor browsing and a gallery in main.js and templates | Manual controls, keyboard access, no autoplay or trackers | Let visitors explore the bakery’s photos |
| 9 | Improve output checks in build_preview.py | Detect broken local paths before publishing without logging visitors | Check the exported site for broken links |
| 10 | Respect motion and viewport preferences in style.css | Reduced motion and mobile controls without covered content | Respect visitor display preferences |
| 11 | Add Playwright and axe test infrastructure and a locked test toolchain | Local, isolated static server with no production writes | Make browser checks reproducible |
| 12 | Exercise discovery, menu, gallery, navigation and contact in tests | Test mobile and desktop, keyboard, no-script and accessibility | Cover the main customer journeys |
| 13 | Review dependencies, asset sizes and runtime behavior | Audit and measure loads, avoid third-party scripts and large images | Keep the bakery pages light |
| 14 | Extend CI and refresh docs/ | Export passes and matches the tracked Pages files, no deployment privileges in tests | Verify Pages output before release |
| 15 | Update README.md and owner notes | Document setup, content, privacy, hosting and rollback without credentials | Explain how to maintain the site |
| 16 | Push tested changes to MaxP2027/chicos-oven | Verify remote commit and release scope. Preserve separate domain and DNS | Publish the reviewed Git history |
| 17 | Check remote status, Pages and handoff | Distinguish branch preview, Pages and the independently hosted business website | Record verified release evidence |

Browser tests follow phase 11. Before then use Flask responses, content validation and the static export. Target WCAG 2.2 AA, no horizontal scrolling at 375px and under 1 MB for the initial home view. Avoid unrelated infrastructure or hosting charges.
