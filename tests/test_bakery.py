import unittest
from urllib.parse import urlsplit

from bakery import content
from bakery.app import app


class BakeryTests(unittest.TestCase):
    def test_public_pages(self):
        browser = app.test_client()
        for path in ("/", "/menu", "/donuts", "/custom-donuts-gallery", "/contact-us",
                     "/about-us", "/privacy-policy", "/terms-and-conditions"):
            with self.subTest(path=path):
                response = browser.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.text.count("<h1"), 1)
                self.assertFalse(response.headers.get("Set-Cookie"))
        self.assertEqual(browser.get("/missing").status_code, 404)
        self.assertEqual(browser.post("/menu").status_code, 405)

    def test_published_prices(self):
        for category in content.MENU.values():
            self.assertTrue(category["items"])
            for name, price in category["items"]:
                self.assertTrue(name.strip())
                self.assertRegex(price, r"^\d+\.\d{2}$")

    def test_external_services(self):
        links = list(content.LINKS.values())
        links.extend(url for _, _, url in content.PARTNERS + content.PRESS)
        for link in links:
            with self.subTest(link=link):
                parsed = urlsplit(link)
                self.assertEqual(parsed.scheme, "https")
                self.assertTrue(parsed.hostname)
                self.assertIsNone(parsed.username)

    def test_static_links(self):
        from build_preview import check_links, PageLinks, relative_url
        import re

        source = '<a href="/menu#pizza">Slice</a>'
        html = re.sub(r'\b(href|src)="(/(?!/)[^"]*)"', relative_url, source)
        self.assertIn('href="menu.html#pizza"', html)
        home, menu = PageLinks(), PageLinks()
        home.feed(html)
        with self.assertRaisesRegex(ValueError, "missing section"):
            check_links({"index.html": home, "menu.html": menu})
        menu.feed('<section id="pizza">')
        check_links({"index.html": home, "menu.html": menu})
