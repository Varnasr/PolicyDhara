"""The ImpactMojo bar is a copied script and stylesheet in public/site-chrome.

A missing file, a theme key that differs from the one the head script reads, or a
slot the router replaces on navigation all render without an error.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = (ROOT / "src/layouts/Base.astro").read_text(encoding="utf-8")
BAR = ROOT / "public/site-chrome"


def test_the_layout_loads_the_bar():
    for name in ("site-chrome.js", "site-chrome.css"):
        assert f"${{base}}site-chrome/{name}" in BASE
        assert (BAR / name).is_file()


def test_the_tab_shows_the_impactmojo_icon():
    for rel, name in (("icon", "favicon.png"), ("apple-touch-icon", "logo.png")):
        assert re.search(rf'<link rel="{rel}"[^>]*href={{`\${{base}}site-chrome/{re.escape(name)}`}}', BASE), name
        assert (BAR / name).is_file()


def test_the_bar_and_the_head_script_share_a_theme_key():
    slot = re.search(r'data-im-bar data-theme-key="([^"]+)"', BASE)
    assert slot, "the slot for the bar is missing"
    assert f"localStorage.getItem('{slot.group(1)}')" in BASE.split("</head>")[0]


def test_the_bar_survives_navigation():
    slot = re.search(r"<div class=\"im-bar-slot\"[^>]*>", BASE).group(0)
    assert "transition:persist" in slot


def test_every_file_the_stylesheet_names_is_present():
    css = (BAR / "site-chrome.css").read_text(encoding="utf-8")
    for ref in re.findall(r"url\('([^']+)'\)", css):
        assert (BAR / ref).is_file(), ref
