"""Check the deployed URL contracts against a production-style local build."""

import gzip
import json
import unittest
import xml.etree.ElementTree as ET

from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup
from doukimd.build import page_catalog
from markdown_it import MarkdownIt

from scripts.prepare import split_document

SITE = Path("site")
DOMAIN = "https://opensciencelabs.org/"


class SiteChecks(unittest.TestCase):
    """Check final artifacts after rendering without executing site plugins."""

    @classmethod
    def setUpClass(cls):
        """Read the same prepared tree that supplied the build."""
        cls.catalog = page_catalog(Path("doukimd.yaml"))
        cls.urls = {page.canonical_url for page in cls.catalog}

    def test_public_files(self):
        """Keep domain, funding, analytics schema and article downloads."""
        for name in (
            "CNAME",
            ".well-known/funding-manifest-urls",
            "analytics/schema.json",
        ):
            self.assertEqual(
                (SITE / name).read_bytes(), (Path("pages") / name).read_bytes()
            )
        self.assertEqual(
            (SITE / "CNAME").read_text().strip(), urlsplit(DOMAIN).hostname
        )
        for source in Path("pages/blog").rglob("*.qmd"):
            self.assertEqual(
                (SITE / source.relative_to("pages")).read_bytes(),
                source.read_bytes(),
            )

    def test_quarto_root_links(self) -> None:
        """Check root links from the final URL, including index-en/."""
        markdown = MarkdownIt()
        for page in self.catalog:
            if not page.origin or not page.origin.endswith(".qmd"):
                continue
            _, body = split_document(Path(page.origin))
            targets = {
                urljoin(DOMAIN, href)
                for token in markdown.parse(body)
                for link in token.children or []
                if link.type == "link_open"
                and (href := link.attrGet("href")).startswith("/")
            }
            if not targets:
                continue
            output = SITE / page.public_path.lstrip("/") / "index.html"
            html = BeautifulSoup(output.read_text(), "html.parser")
            published = {
                urljoin(page.canonical_url, link["href"])
                for link in html.select(".post_body a[href]")
            }
            with self.subTest(article=page.origin):
                for target in targets:
                    self.assertIn(target, published)

    def test_publishing(self):
        """Keep both RSS feeds and both sitemap representations consistent."""
        sitemap = (SITE / "sitemap.xml").read_bytes()
        archive = (SITE / "sitemap.xml.gz").read_bytes()
        self.assertEqual(gzip.decompress(archive), sitemap)
        self.assertEqual(
            {
                node.text
                for node in ET.fromstring(sitemap).iterfind(".//{*}loc")
            },
            self.urls,
        )
        for suffix in ("created", "updated"):
            feed = ET.parse(SITE / f"feed_rss_{suffix}.xml")
            items = feed.findall("./channel/item")
            self.assertTrue(items)
            for item in items:
                self.assertIn(item.findtext("link").split("?")[0], self.urls)

    def test_search(self):
        """Every record must target an actual page and fragment."""
        anchors = {}
        for page in self.catalog:
            output = SITE / page.public_path.lstrip("/") / "index.html"
            html = BeautifulSoup(output.read_text(), "html.parser")
            url = page.canonical_url
            self.assertEqual(
                html.select_one('link[rel="canonical"]')["href"], url
            )
            self.assertEqual(
                html.select_one('meta[property="og:url"]')["content"], url
            )
            anchors[url] = {node["id"] for node in html.select("[id]")}
        records = json.loads((SITE / "search.json").read_bytes())
        self.assertTrue(records)
        for record in records:
            self.assertEqual(record["schema_version"], 1)
            url, _, fragment = urljoin(DOMAIN, record["url"]).partition("#")
            self.assertIn(url, anchors)
            if fragment:
                self.assertIn(unquote(fragment), anchors[url])


if __name__ == "__main__":
    unittest.main()
