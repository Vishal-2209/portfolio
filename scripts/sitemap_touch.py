"""Bump <lastmod> for the pages touched today in both sitemap copies.

Run with: python scripts/sitemap_touch.py
"""

import re
from pathlib import Path

TODAY = "2026-10-25"
TOUCH = {
    "https://www.va7.dev/",
    "https://www.va7.dev/links",
    "https://www.va7.dev/projects",
    "https://www.va7.dev/projects/lawprix",
    "https://www.va7.dev/projects/nexus",
    "https://www.va7.dev/projects/stayora",
    "https://www.va7.dev/articles",
}
BLOCK = re.compile(r"(<url>\s*<loc>(.*?)</loc>\s*<lastmod>)(.*?)(</lastmod>)", re.S)


def touch(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    changed = []

    def repl(m: re.Match) -> str:
        if m.group(2) in TOUCH:
            changed.append(m.group(2))
            return m.group(1) + TODAY + m.group(4)
        return m.group(0)

    new = BLOCK.sub(repl, text)
    path.write_text(new, encoding="utf-8")
    print(f"{path}: {len(changed)} urls bumped -> {TODAY}")


for name in ("sitemap.xml", "static/sitemap.xml"):
    touch(Path(name))
