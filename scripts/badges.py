#!/usr/bin/env python3
"""xnet-badges-tool: one CLI for static, dynamic, raster, 3D and bead badges.

Stdlib only. Covers shields.io URL grammar, endpoint-badge JSON schema,
raster mirror, Badge3D STL export and Badge Beadgrid patterns.
"""
import argparse
import json
import sys
from urllib.parse import quote

STYLES = ("plastic", "flat", "flat-square", "for-the-badge", "social")
BASE = "https://img.shields.io"


def esc(text: str) -> str:
    """Encode one badge path segment: space->_ , _->__, -->-- (shields grammar)."""
    return text.replace("_", "__").replace(" ", "_").replace("-", "--")


def static_url(label="", message="", color="blue", style="flat", logo="",
               logo_color="", label_color="", cache_seconds=0) -> str:
    if label:
        path = f"{esc(label)}-{esc(message)}-{quote(color, safe='')}"
    else:
        path = f"{esc(message)}-{quote(color, safe='')}"
    q = []
    if style and style != "flat":
        q.append(f"style={style}")
    if logo:
        q.append(f"logo={quote(logo)}")
    if logo_color:
        q.append(f"logoColor={quote(logo_color)}")
    if label_color:
        q.append(f"labelColor={quote(label_color)}")
    if cache_seconds:
        q.append(f"cacheSeconds={int(cache_seconds)}")
    return f"{BASE}/badge/{path}" + ("?" + "&".join(q) if q else "")


def markdown_badge(url: str, alt: str = "badge", link: str = "") -> str:
    img = f"![{alt}]({url})"
    return f"[{img}]({link})" if link else img


def endpoint_json(label: str, message: str, color: str = "blue",
                  named_logo: str = "", is_error: bool = False) -> dict:
    """Schema for shields /badge/endpoint + dynamic json/yaml/xml/toml backends."""
    out = {"schemaVersion": 1, "label": label, "message": message, "color": color}
    if named_logo:
        out["namedLogo"] = named_logo
    if is_error:
        out["isError"] = True
    return out


def endpoint_badge_url(data_url: str, style: str = "flat",
                       prefix: str = "", suffix: str = "") -> str:
    q = f"url={quote(data_url, safe='')}"
    if prefix:
        q += f"&prefix={quote(prefix)}"
    if suffix:
        q += f"&suffix={quote(suffix)}"
    if style != "flat":
        q += f"&style={style}"
    return f"{BASE}/endpoint?{q}"


def raster_url(badge_url: str) -> str:
    """Same path on the raster mirror (PNG for Slack/HTML mail)."""
    return badge_url.replace("img.shields.io", "raster.shields.io", 1)


def stl_link(badge_url: str) -> str:
    # shortcut: exact query param of 3d.shields.io unverified, paste-URL fallback works
    return f"https://3d.shields.io/?url={quote(badge_url, safe='')}"


def bead_link(badge_url: str) -> str:
    # shortcut: exact query param of beads.shields.io unverified, paste-URL fallback works
    return f"https://beads.shields.io/?url={quote(badge_url, safe='')}"


CATALOG = [
    ("Shields.io", "https://shields.io/", "originalni servis, 2014, badge-maker JS"),
    ("Badgen.net", "https://badgen.net/", "brzi servis, classic+flat"),
    ("For The Badge", "https://forthebadge.com/", "static boxy stil (?style=for-the-badge)"),
    ("gradient-badge", "https://github.com/bokub/gradient-badge", "gradient classic/flat"),
    ("Endpoint Badges Directory", "https://github.com/badges/endpoint-badges-directory", "API-ji kompatibilni s endpoint badgeom"),
    ("Badge3D", "https://3d.shields.io/", "badge -> 3D model -> STL za print"),
    ("Badge Beadgrid", "https://beads.shields.io/", "badge -> fuse bead pattern"),
    ("squint", "https://github.com/badges/squint/", "Rust+libcairo raster proxy (nasljednik svg-to-image-proxy)"),
    ("Simple Icons", "https://simpleicons.org/", "ikone za ?logo= slugove"),
    ("Custom Icon Badges", "https://github.com/DenverCoder1/custom-icon-badges", "Octicons + vlastite ikone na shields.io"),
]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="badges", description="Unified badges toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("static", help="static badge URL + markdown")
    s.add_argument("--label", default="")
    s.add_argument("--message", required=True)
    s.add_argument("--color", default="blue")
    s.add_argument("--style", default="flat", choices=STYLES)
    s.add_argument("--logo", default="")
    s.add_argument("--link", default="")

    e = sub.add_parser("endpoint-json", help="print endpoint-badge JSON schema")
    e.add_argument("--label", required=True)
    e.add_argument("--message", required=True)
    e.add_argument("--color", default="blue")

    e2 = sub.add_parser("endpoint-url", help="wrap a JSON API into an endpoint badge URL")
    e2.add_argument("--data-url", required=True)
    e2.add_argument("--style", default="flat", choices=STYLES)

    r = sub.add_parser("raster", help="PNG mirror URL of a shields badge")
    r.add_argument("--url", required=True)

    t = sub.add_parser("stl", help="Badge3D link for a shields badge")
    t.add_argument("--url", required=True)

    b = sub.add_parser("beads", help="Beadgrid pattern link for a shields badge")
    b.add_argument("--url", required=True)

    sub.add_parser("catalog", help="list known badge services/tools")

    a = p.parse_args(argv)
    if a.cmd == "static":
        url = static_url(a.label, a.message, a.color, a.style, a.logo)
        print(url)
        print(markdown_badge(url, a.message or a.label, a.link))
    elif a.cmd == "endpoint-json":
        print(json.dumps(endpoint_json(a.label, a.message, a.color), indent=2))
    elif a.cmd == "endpoint-url":
        print(endpoint_badge_url(a.data_url, a.style))
    elif a.cmd == "raster":
        print(raster_url(a.url))
    elif a.cmd == "stl":
        print(stl_link(a.url))
    elif a.cmd == "beads":
        print(bead_link(a.url))
    elif a.cmd == "catalog":
        for name, url, note in CATALOG:
            print(f"- {name} <{url}> — {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
