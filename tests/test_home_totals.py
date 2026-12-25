"""The site prints one total for policy documents.

Until 25 December 2026 the home page said 802 policy documents at the top and
880 lower down, and the Browse page said 842. The first count left out tenders
and recruitment notices, the second added bills and drafts. Every printed total
now comes from getKindCounts() in src/lib/data.ts.
"""

import re
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
HOME = SRC / "pages" / "index.astro"
BROWSE = SRC / "pages" / "policies" / "index.astro"


def problems(home: str, browse: str) -> list[str]:
    found = []
    body = home.split("\n---\n", 1)[1]
    if re.search(r"\{[^{}]*(?:instruments|processItems|allPolicies)\b[^\n]*\.length", body):
        found.append("the home page prints a total of its own")
    if body.count("kindCounts.instrument") != 2:
        found.append("the figure and the link must both print kindCounts.instrument")
    if "policies/?kind=instrument" not in body:
        found.append("the link must open the documents it counts")
    if "getKindCounts()" not in browse:
        found.append("the Browse page counts kinds for itself")
    if "policy documents, news left out" in browse:
        found.append("the Browse page calls every kind of record a policy document")
    return found


def test_one_total_for_policy_documents():
    assert problems(HOME.read_text(encoding="utf-8"), BROWSE.read_text(encoding="utf-8")) == []


def test_the_old_totals_are_caught():
    home = HOME.read_text(encoding="utf-8")
    browse = BROWSE.read_text(encoding="utf-8")
    old = home.replace("{kindCounts.instrument.toLocaleString()}", "{instruments.length.toLocaleString()}", 1)
    assert old != home and problems(old, browse)
    link = home.replace("policies/?kind=instrument", "policies/", 1)
    assert link != home and problems(link, browse)
    wide = browse.replace("documents, news left out", "policy documents, news left out", 1)
    assert wide != browse and problems(home, wide)
