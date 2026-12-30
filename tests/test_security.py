from html.parser import HTMLParser
from pathlib import Path
import unittest


class BlankLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.unsafe_links = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        attributes = dict(attrs)
        if attributes.get("target") == "_blank":
            rel = set(attributes.get("rel", "").lower().split())
            if not {"noopener", "noreferrer"}.issubset(rel):
                self.unsafe_links.append(attributes.get("href", ""))


class StaticSecurityTests(unittest.TestCase):
    def test_blank_links_have_noopener_and_noreferrer(self):
        parser = BlankLinkParser()
        parser.feed((Path(__file__).parents[1] / "index.html").read_text())
        self.assertEqual(parser.unsafe_links, [])


if __name__ == "__main__":
    unittest.main()
