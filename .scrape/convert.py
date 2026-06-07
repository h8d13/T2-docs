#!/usr/bin/env python
"""Reproducible import of the T2 DocBook handbook into MkDocs markdown.

Self-contained: fetches the index, walks the TOC for the page list, downloads
every page + image into raw/ (cached, skipped if present), strips nav chrome,
rewrites internal .html links to .md, and emits docs/handbook/*.md plus a
chapter-nested nav fragment (nav.txt) for mkdocs.yml.

Run:  .scrape/venv/bin/python .scrape/convert.py
Deps: beautifulsoup4 markdownify lxml   (see .scrape/requirements.txt)
"""
import re
import sys
import time
import urllib.request
import warnings
from pathlib import Path

from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning
from markdownify import markdownify

# pages are XHTML (XML doctype) but parse fine via the HTML parser
warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

BASE = "https://t2linux.com/handbook/html"
UA = "t2-handbook-mirror/1.0 (mkdocs import)"

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / ".scrape" / "raw"
OUT = ROOT / "docs" / "handbook"
IMG = OUT / "images"

# DocBook page = navheader + content + navfooter (+ stray svnbook template footer).
# The in-page toc / list-of-* blocks duplicate the MkDocs nav, so drop them too.
CHROME = [
    ("div", {"class": "navheader"}),
    ("div", {"class": "navfooter"}),
    ("div", {"id": "svn-footer"}),
    ("div", {"class": "toc"}),
    ("div", {"class": "list-of-figures"}),
    ("div", {"class": "list-of-tables"}),
]


def fetch(url: str, dest: Path, binary: bool = False) -> None:
    """Download url -> dest, skipping if already cached."""
    if dest.exists():
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    dest.write_bytes(data if binary else data)
    time.sleep(0.2)  # be polite to the host


def page_list() -> list[str]:
    """Ordered, de-duplicated handbook pages, index first."""
    fetch(f"{BASE}/index.html", RAW / "index.html")
    soup = BeautifulSoup((RAW / "index.html").read_text(), "lxml")
    pages, seen = ["index.html"], {"index.html"}
    for a in soup.select("div.toc a[href]"):
        href = a["href"].split("#")[0]
        if re.match(r"^t2[\w.-]*\.html$", href) and href not in seen:
            seen.add(href)
            pages.append(href)
    return pages


def slug(href: str) -> str:
    return "handbook/" + re.sub(r"\.html.*$", ".md", href)


def squash(a) -> str:
    return re.sub(r"\s+", " ", a.get_text(strip=True))


def html_to_md(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")
    for name, attrs in CHROME:
        for el in soup.find_all(name, attrs=attrs):
            el.decompose()
    # the page title is an h2.title (no h1), so Material injects the nav title as
    # a second heading; promote it to h1 so the page has a single title
    page_title = soup.find(class_="title")
    if page_title and page_title.name in ("h1", "h2", "h3", "h4"):
        page_title.name = "h1"
    for a in soup.find_all("a", href=True):
        if re.match(r"^[\w.-]+\.html(#.*)?$", a["href"]):
            a["href"] = re.sub(r"\.html(#|$)", r".md\1", a["href"])
    md = markdownify(str(soup.body or soup), heading_style="ATX", bullets="-")
    md = md.replace("\xa0", " ")  # DocBook uses nbsp in "Chapter 1." style labels
    return re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"


def build_nav() -> str:
    """Chapter-nested nav from the TOC: top-level entries are sections, their
    direct sect1 children are leaf pages (deeper levels are same-page anchors)."""
    soup = BeautifulSoup((RAW / "index.html").read_text(), "lxml")
    top = soup.find("div", class_="toc").find("dl", recursive=False)
    # bare entries (no "Title:") are section index pages via Material navigation.indexes:
    # the section header itself links to them, so a chapter is not repeated as its own child
    lines = ["  - Handbook:", "      - handbook/index.md"]
    seen = {"index.html"}
    for dt in top.find_all("dt", recursive=False):
        a = dt.find("a", href=True)
        if not a:
            continue
        parent = a["href"].split("#")[0]
        dd = dt.find_next_sibling("dd")
        sub = dd.find("dl", recursive=False) if dd else None
        kids = []
        if sub:
            for kdt in sub.find_all("dt", recursive=False):
                ka = kdt.find("a", href=True)
                if not ka:
                    continue
                kf = ka["href"].split("#")[0]
                if kf in seen or kf == parent:
                    continue
                seen.add(kf)
                kids.append((squash(ka), slug(kf)))
        title = squash(a)
        if kids:
            lines.append(f"      - {title}:")
            if parent not in seen:
                seen.add(parent)
                lines.append(f"          - {slug(parent)}")  # section index page
            lines += [f"          - {t}: {p}" for t, p in kids]
        else:
            seen.add(parent)
            lines.append(f"      - {title}: {slug(parent)}")
    return "\n".join(lines) + "\n"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    pages = page_list()
    for page in pages:
        fetch(f"{BASE}/{page}", RAW / page)
        html = (RAW / page).read_text(encoding="utf-8", errors="replace")
        # mirror any images the page references
        for src in re.findall(r'<img[^>]+src="(images/[^"]+)"', html):
            fetch(f"{BASE}/{src}", IMG / Path(src).name, binary=True)
        out = OUT / page.replace(".html", ".md")
        out.write_text(html_to_md(html), encoding="utf-8")
    (ROOT / ".scrape" / "nav.txt").write_text(build_nav(), encoding="utf-8")
    print(f"wrote {len(pages)} pages to {OUT}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
