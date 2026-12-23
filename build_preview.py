"""Build the GitHub Pages project site and check links, including URL fragments."""
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from bakery.app import PAGES, app

ROOT = Path(__file__).resolve().parent
DEST = ROOT / "docs"
ROUTES = {"/" if slug == "home" else f"/{slug}":
          "index.html" if slug == "home" else f"{slug}.html" for slug in PAGES}


def relative_url(match):
    # Keep anchors intact. /menu#pizza must also work at /chicos-oven/menu.html.
    attr, value = match.groups()
    url = urlsplit(value)
    if url.path.startswith("/static/"):
        target = url.path.lstrip("/")
    else:
        target = ROUTES[url.path]
    return f'{attr}="{url._replace(path=target).geturl()}"'


class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = set()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == "id" and value:
                self.targets.add(value)
            if name in ("href", "src") and value:
                self.links.add(value)


def check_links(pages):
    for filename, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme in ("https", "tel"):
                continue
            target = url.path or filename
            if url.scheme or url.netloc or target.startswith("/") or ".." in target.split("/"):
                raise ValueError(f"{filename} has an invalid link: {link}")
            if target not in pages and not (target.startswith("static/") and (DEST / target).is_file()):
                raise ValueError(f"{filename} links to a missing file: {link}")
            if url.fragment and target in pages and url.fragment not in pages[target].targets:
                raise ValueError(f"{filename} links to a missing section: {link}")


def build():
    DEST.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "bakery/static", DEST / "static", dirs_exist_ok=True)
    (DEST / ".nojekyll").touch()
    client = app.test_client()
    pages = {}
    for route, filename in ROUTES.items():
        response = client.get(route)
        if response.status_code != 200:
            raise RuntimeError(f"{route}: HTTP {response.status_code}")
        html = re.sub(r'\b(href|src)="(/(?!/)[^"]*)"', relative_url, response.text)
        # Jinja control lines leave whitespace-only rows in the generated files.
        html = "\n".join(line.rstrip() for line in html.splitlines() if line.strip()) + "\n"
        if "{{" in html or "{%" in html:
            raise ValueError(f"Unrendered template: {filename}")
        pages[filename] = PageLinks()
        pages[filename].feed(html)
        (DEST / filename).write_text(html, encoding="utf-8")
    check_links(pages)
    print(f"Exported and checked {len(pages)} pages in {DEST}")


if __name__ == "__main__":
    build()
