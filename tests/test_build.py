from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from build import ORIGIN, ROUTES, build


class Page(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        directory = TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.output = Path(directory.name) / "site"
        build(cls.output)

    def test_all_pages_link_to_their_language_equivalent(self):
        for translations in ROUTES.values():
            for language, alternate in (("de", "en"), ("en", "de")):
                with self.subTest(path=translations[language]):
                    page = Page(self.output / translations[language].lstrip("/") / "index.html")
                    self.assertIn(("html", {"lang": language}), page.elements)
                    self.assertIn(("link", {
                        "rel": "alternate", "hreflang": alternate, "href": ORIGIN + translations[alternate],
                    }), page.elements)
                    self.assertTrue(any(tag == "a" and attrs.get("hreflang") == alternate
                                        and attrs["href"] == translations[alternate]
                                        for tag, attrs in page.elements))
                    self.assertEqual(sum(tag == "h1" for tag, _ in page.elements), 1)
                    self.assertFalse(any("noindex" in attrs.get("content", "").lower() for _, attrs in page.elements))
                    self.assertIn(("link", {"rel": "canonical", "href": ORIGIN + translations[language]}), page.elements)

    def test_crawler_files_cover_every_public_page(self):
        tree = ET.parse(self.output / "sitemap.xml")
        urls = {node.text for node in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
        self.assertEqual(urls, {ORIGIN + route for locales in ROUTES.values() for route in locales.values()})
        self.assertIn(f"Sitemap: {ORIGIN}/sitemap.xml", (self.output / "robots.txt").read_text())

    def test_links_assets_and_fragments_resolve(self):
        pages = {
            path: Page(self.output / path.lstrip("/") / "index.html")
            for translations in ROUTES.values()
            for path in translations.values()
        }
        for path, page in pages.items():
            for tag, attrs in page.elements:
                self.assertNotIn(tag, {"iframe", "form"})
                if tag == "script":
                    self.assertEqual(attrs, {"type": "application/ld+json"})
                for key in ("href", "src"):
                    if key not in attrs:
                        continue
                    target = urlsplit(attrs[key])
                    with self.subTest(path=path, target=attrs[key]):
                        if target.scheme:
                            self.assertIn(tag, {"a", "link"})
                            self.assertIn(target.scheme, {"https", "mailto", "tel"})
                            continue
                        address = target.path or path
                        if address in pages:
                            if target.fragment:
                                self.assertTrue(any(node.get("id") == target.fragment
                                                    for _, node in pages[address].elements))
                        else:
                            self.assertTrue((self.output / address.lstrip("/")).is_file())

    def test_every_header_has_all_legal_pages(self):
        for language in ("de", "en"):
            expected = {translations[language] for key, translations in ROUTES.items() if key != "home"}
            for translations in ROUTES.values():
                file = self.output / translations[language].lstrip("/") / "index.html"
                header = file.read_text(encoding="utf-8").split("<header", 1)[1].split("</header>", 1)[0]
                page = HTMLParser()
                hrefs = set()

                def collect(tag, attrs):
                    if tag == "a":
                        hrefs.add(dict(attrs)["href"])

                page.handle_starttag = collect
                page.feed(header)
                self.assertTrue(expected.issubset(hrefs))

    def test_home_uses_screenshots_for_its_language(self):
        for language, route in ROUTES["home"].items():
            with self.subTest(language=language):
                page = Page(self.output / route.lstrip("/") / "index.html")
                screenshots = [attrs["src"] for tag, attrs in page.elements
                               if tag == "img" and attrs["src"].endswith(".webp")]
                self.assertEqual(screenshots, [
                    f"/assets/timetable-android-{language}.webp",
                    f"/assets/timetable-desktop-{language}.webp",
                ])
