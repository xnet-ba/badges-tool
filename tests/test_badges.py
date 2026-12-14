"""Smoke tests for scripts/badges.py (stdlib only: python3 -m unittest)."""
import unittest
from scripts.badges import (
    static_url, markdown_badge, endpoint_json, endpoint_badge_url,
    raster_url, stl_link, bead_link,
)


class TestBadges(unittest.TestCase):
    def test_static_grammar(self):
        u = static_url("any text", "you like", "blue")
        self.assertEqual(u, "https://img.shields.io/badge/any_text-you_like-blue")

    def test_static_escapes(self):
        u = static_url("a_b", "x-y", "red")
        self.assertIn("a__b-x--y-red", u)

    def test_static_opts(self):
        u = static_url("", "msg", "green", style="for-the-badge", logo="github")
        self.assertIn("style=for-the-badge", u)
        self.assertIn("logo=github", u)

    def test_markdown(self):
        m = markdown_badge("https://img.shields.io/badge/a-b-blue", "a", "https://x.io")
        self.assertEqual(m, "[![a](https://img.shields.io/badge/a-b-blue)](https://x.io)")

    def test_endpoint_schema(self):
        d = endpoint_json("build", "passing", "brightgreen")
        self.assertEqual(d, {"schemaVersion": 1, "label": "build",
                             "message": "passing", "color": "brightgreen"})

    def test_endpoint_url(self):
        u = endpoint_badge_url("https://api.x.io/status.json")
        self.assertTrue(u.startswith("https://img.shields.io/endpoint?url="))

    def test_raster(self):
        u = raster_url("https://img.shields.io/badge/a-b-blue")
        self.assertTrue(u.startswith("https://raster.shields.io/badge/"))

    def test_fab_links(self):
        b = "https://img.shields.io/badge/a-b-blue"
        self.assertIn("3d.shields.io", stl_link(b))
        self.assertIn("beads.shields.io", bead_link(b))


if __name__ == "__main__":
    unittest.main()
