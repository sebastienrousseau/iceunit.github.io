#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Write the site's brand keys into the front matter of every page.

The layouts are the anonymous Manual theme: the site name, logo, links,
images and copyright holder come from front matter, and ssg gives a
layout no site-wide variables and no nested front matter. So every page
carries the same flat keys, kept in brand files (one `key: value` line
each) and copied in by this script:

    brand/site.yml          every page
    brand/section-<dir>.yml every page under <content>/<dir>/ (the sidebar)

It also marks the current page: `side_G_N_cur` on the sidebar link whose
URL is the page's, and `nav_N_cur` on the top-bar link whose section
(`nav_N_section`) contains the page.

    python3 scripts/brand_keys.py            # rewrite the content in place
    python3 scripts/brand_keys.py --check    # fail if any page is stale

Idempotent: a second run changes nothing.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KEY = re.compile(r"^([A-Za-z0-9_]+):(.*)$")
SIDE_URL = re.compile(r"side_(\d+)_(\d+)_url")
NAV_SECTION = re.compile(r"nav_(\d+)_section")
MARKS = re.compile(r"(side_\d+_\d+|nav_\d+)_cur")
PAGE_CURRENT = ' aria-current=\\"page\\"'
SECTION_CURRENT = ' aria-current=\\"true\\"'

Brand = list[tuple[str, str]]


def read_brand(path: Path) -> Brand:
    """The `key: value` lines of a brand file, in order."""
    pairs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = KEY.match(line)
        if not m:
            raise SystemExit(f"{path}: not a flat `key: value` line: {line!r}")
        pairs.append((m.group(1), line))
    return pairs


def unquote(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] == '"':
        return raw[1:-1]
    return raw


def page_url(rel: Path) -> str:
    """The URL path a content file is served at."""
    parts = list(rel.with_suffix("").parts)
    if parts == ["index"]:
        return "/"
    return "/" + "/".join(parts) + "/"


def split(text: str, name: str) -> tuple[list[str], list[str]]:
    """Front matter lines and the rest (closing fence onwards)."""
    lines = text.split("\n")
    if lines[0] != "---":
        raise SystemExit(f"{name}: no front matter")
    end = lines.index("---", 1)
    head = lines[1:end]
    if any(line.startswith((" ", "\t")) for line in head):
        raise SystemExit(f"{name}: multi-line front matter values are not supported")
    return head, lines[end:]


def marks(brand: Brand, url: str) -> list[str]:
    """The `_cur` lines for this page: its sidebar link and its section."""
    out = []
    for key, line in brand:
        value = unquote(line.split(":", 1)[1])
        side = SIDE_URL.fullmatch(key)
        if side:
            current = PAGE_CURRENT if value == url else ""
            out.append(f'side_{side.group(1)}_{side.group(2)}_cur: "{current}"')
        nav = NAV_SECTION.fullmatch(key)
        if nav:
            current = SECTION_CURRENT if value and url.startswith(value) else ""
            out.append(f'nav_{nav.group(1)}_cur: "{current}"')
    return out


def is_owned(line: str, owned: set[str]) -> bool:
    """True when this script writes the line's key."""
    m = KEY.match(line)
    return bool(m) and (m.group(1) in owned or bool(MARKS.fullmatch(m.group(1))))


def rewrite(text: str, brand: Brand, owned: set[str], url: str, name: str) -> str:
    head, body = split(text, name)
    kept = [line for line in head if not is_owned(line, owned)]
    out = [line for _, line in brand]
    return "\n".join(["---", *kept, *out, *marks(brand, url), *body])


def sync(content: Path, brand_dir: Path, check: bool) -> list[str]:
    """Rewrite (or, with check, only list) the pages that are out of date."""
    site = read_brand(brand_dir / "site.yml")
    sections = {
        p.stem[len("section-") :]: read_brand(p)
        for p in sorted(brand_dir.glob("section-*.yml"))
    }
    owned = {k for k, _ in site} | {k for b in sections.values() for k, _ in b}
    stale = []
    for md in sorted(content.rglob("*.md")):
        rel = md.relative_to(content)
        top = rel.parts[0] if len(rel.parts) > 1 else ""
        brand = site + sections.get(top, [])
        text = md.read_text(encoding="utf-8")
        new = rewrite(text, brand, owned, page_url(rel), str(md))
        if new == text:
            continue
        stale.append(str(md))
        if not check:
            md.write_text(new, encoding="utf-8")
    return stale


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--content", default="_posts")
    ap.add_argument("--brand", default="brand")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    brand_dir = Path(args.brand)
    if not (brand_dir / "site.yml").is_file():
        raise SystemExit(f"{brand_dir}/site.yml is missing")
    stale = sync(Path(args.content), brand_dir, args.check)
    if args.check and stale:
        print("brand keys out of date (run make brand):", *stale, sep="\n  ")
        return 1
    print(f"brand keys: {len(stale)} page(s) {'stale' if args.check else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
