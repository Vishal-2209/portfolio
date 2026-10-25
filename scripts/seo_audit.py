"""Smoke-check every portfolio route: status code, canonical, description,
Open Graph tags, and JSON-LD validity. Run: python scripts/seo_audit.py"""

import json
import re
import time
import urllib.request

BASE = "http://127.0.0.1:5000"
ROUTES = ["/", "/links", "/projects", "/projects/stayora", "/projects/lawprix",
          "/projects/nexus", "/articles", "/articles/1", "/articles/2",
          "/sitemap.xml", "/robots.txt", "/feed.xml"]

JSON_LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
META = {
    "title": re.compile(r"<title>(.*?)</title>", re.S),
    "description": re.compile(r'<meta name="description" content="(.*?)"/>', re.S),
    "canonical": re.compile(r'<link rel="canonical" href="(.*?)"/>', re.S),
    "og:image": re.compile(r'<meta property="og:image" content="(.*?)"/>', re.S),
}


def get(path: str) -> str:
    last = None
    for _ in range(20):
        try:
            with urllib.request.urlopen(BASE + path, timeout=10) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as exc:  # server still booting
            last = exc
            time.sleep(0.5)
    raise SystemExit(f"cannot reach {path}: {last}")


def main() -> None:
    problems = []
    for route in ROUTES:
        html = get(route)
        print(f"\n=== {route} ===")

        if route.endswith((".xml", ".txt")) or route == "/feed.xml":
            print("  ok (feed/asset)")
            continue

        for name, rx in META.items():
            m = rx.search(html)
            if not m:
                problems.append(f"{route}: missing {name}")
                print(f"  MISSING {name}")
                continue
            value = m.group(1)
            if name == "description" and len(value) > 165:
                problems.append(f"{route}: description too long ({len(value)})")
            print(f"  {name}: {value[:88]}{'…' if len(value) > 88 else ''}")

        blocks = JSON_LD.findall(html)
        for raw in blocks:
            try:
                data = json.loads(raw)
            except json.JSONDecodeError as exc:
                problems.append(f"{route}: invalid JSON-LD {exc}")
                print(f"  BAD JSON-LD: {exc}")
                continue
            kind = data.get("@type", "?")
            print(f"  jsonld ok: {kind}")

        if not blocks:
            problems.append(f"{route}: no JSON-LD")

    # every og:image must resolve locally
    print("\n=== og:image assets ===")
    for route in ["/", "/links", "/projects", "/projects/stayora", "/projects/lawprix", "/projects/nexus"]:
        html = get(route)
        url = META["og:image"].search(html)
        if not url:
            continue
        path = url.group(1).replace("https://www.va7.dev", "")
        try:
            with urllib.request.urlopen(BASE + path, timeout=10) as r:
                print(f"  {r.status} {path}")
        except Exception as exc:
            problems.append(f"og:image broken on {route}: {path} ({exc})")
            print(f"  BROKEN {path}")

    print("\n=== RESULT ===")
    if problems:
        for p in problems:
            print("  !", p)
    else:
        print("  all checks passed")


if __name__ == "__main__":
    main()
