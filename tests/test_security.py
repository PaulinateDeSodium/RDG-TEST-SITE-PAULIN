"""Contrôles de la maquette statique, sans dépendance externe."""

import re
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path


MEDIA_SUFFIXES = frozenset("""
    jpg jpeg jpe jfif png apng webp gif bmp tiff tif avif heic heif jxl dng cr2 cr3 nef arw raw psd
    mp4 mov m4v webm mkv avi mpeg mpg mpv m2ts mts wmv 3gp flv ogv
    zip tar tgz gz bz2 xz 7z rar zst
""".split())


def contains_media(path, data):
    if path.lower().rsplit(".", 1)[-1] in MEDIA_SUFFIXES:
        return True
    # Détecter aussi les copies renommées et les archives, sans les décompresser.
    if data.startswith((b"\xff\xd8\xff", b"\x89PNG", b"GIF87a", b"GIF89a", b"\x1aE\xdf\xa3",
                        b"PK\x03\x04", b"\x1f\x8b", b"7z\xbc\xaf", b"Rar!", b"BZh",
                        b"\xfd7zXZ", b"\x28\xb5\x2f\xfd")):
        return True
    if data[4:8] == b"ftyp" or data[257:262] == b"ustar":
        return True
    if data.startswith(b"RIFF") and data[8:12] in (b"WEBP", b"AVI "):
        return True
    # Les dessins SVG composés de tracés peuvent rester en version texte.
    return bool(re.search(rb"data:\s*(?:image/|video/|[^\s,]*;base64,)", data, re.I))


class MediaGuard(unittest.TestCase):
    def test_index_without_media(self):
        # Lire les objets indexés, même si les copies de travail ont changé.
        entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"])
        for entry in filter(None, entries.split(b"\0")):
            metadata, path = entry.split(b"\t", 1)
            mode, oid, stage = metadata.split()
            self.assertEqual(stage, b"0", path)
            if mode == b"160000":  # Sous-module, absent de la base des fichiers.
                continue
            data = subprocess.check_output(["git", "cat-file", "blob", oid])
            name = path.decode("utf-8", "surrogateescape")
            self.assertFalse(contains_media(name, data), f"Média ou archive dans l’index : {name!r}")

    def test_detection(self):
        for name, data in [
            ("photo.JpEg", b""), ("clip.MOV", b""), ("export.Zip", b""),
            ("sans-extension", b"\xff\xd8\xff"), ("clip.bin", b"\0\0\0\x18ftypisom"),
            ("sauvegarde", b"PK\x03\x04"), ("dessin.svg", b"data:" b"image/webp;base64,abc"),
            ("page.html", b"DATA:" b"VIDEO/mp4;base64,abc"),
        ]:
            with self.subTest(path=name):
                self.assertTrue(contains_media(name, data))
        self.assertFalse(contains_media("dessin.svg", b"<svg><path/></svg>"))
        self.assertFalse(contains_media("page.html", b'<a href="film.mp4">Film</a>'))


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
