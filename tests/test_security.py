"""Contrôles de la maquette statique, sans dépendance externe."""

import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class PreviewSecurity(unittest.TestCase):
    def test_static_pages(self):
        pages = list(Path(".").rglob("*.html"))
        self.assertIn(Path("index.html"), pages)
        for path in pages:
            with self.subTest(path=path):
                tags = Page(path).tags
                policies = [i for i, (_, attrs) in enumerate(tags)
                            if attrs.get("http-equiv", "").lower() == "content-security-policy"]
                self.assertEqual(len(policies), 1)
                position = policies[0]
                self.assertTrue(all(tag in {"html", "head", "meta"}
                                    for tag, _ in tags[:position]))
                policy = tags[position][1]["content"]
                self.assertCountEqual(
                    [item.strip() for item in policy.split(";") if item.strip()],
                    ["default-src 'none'", "style-src 'self'", "base-uri 'none'",
                     "form-action 'none'"],
                )
                for tag, attrs in tags:
                    self.assertNotIn(tag, {"script", "iframe", "form", "object", "base"})
                    self.assertFalse(any(key.startswith("on") for key in attrs))

    def test_private_files_excluded(self):
        paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
        for path in filter(None, paths):
            name = Path(path).name.lower()
            if name != ".env.example":
                self.assertFalse(name == ".env" or name.startswith(".env."), path)
            self.assertFalse(name.endswith((".key", ".pem", ".p12", ".pfx")), path)


if __name__ == "__main__":
    unittest.main()
