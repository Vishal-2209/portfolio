"""Post-edit checks for static/Vishal_Aidasani_Resume.pdf.

    python scripts/verify_resume.py

1. page count unchanged (1)
2. text: every PGPulse/PG reference is gone, Stayora is in
3. layout: no glyph overlap on any line, title column never touches the date column
4. the pgpulse link annotation now points at stayora
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pypdf import PdfReader

from retarget_resume import PDF, map_pt, parse_tounicode, parse_widths, Walker

reader = PdfReader(str(PDF))
failures: list[str] = []

# ---------------------------------------------------------------- 1. structure
if len(reader.pages) != 1:
    failures.append(f"page count changed: {len(reader.pages)} (expected 1)")
print(f"pages: {len(reader.pages)}")

# ---------------------------------------------------------------- 2. text
text = reader.pages[0].extract_text()
flat = re.sub(r"\s+", " ", text)
print(f"extracted chars: {len(flat)}")

for bad in ("PGPulse", "pgpulse"):
    if bad.lower() in flat.lower():
        failures.append(f"stale reference still present: {bad}")
if re.search(r"\bPG\b", flat):
    failures.append("standalone 'PG' word still present")
if "Stayora" not in flat:
    failures.append("Stayora missing")
if "stayora.va7.dev" not in flat:
    failures.append("stayora.va7.dev missing")
if "Smart Housing Management System" not in flat:
    failures.append("project title line wording missing")

for probe in ("Stayora", "Smart", "Housing", "stayora.va7.dev"):
    idx = flat.find(probe)
    print(f"  {probe:<28} {'ok' if idx >= 0 else 'MISSING'}")

# ---------------------------------------------------------------- 3. layout
page = reader.pages[0]
fonts_raw = page["/Resources"]["/Font"]
fonts = {}
for name, fobj in fonts_raw.items():
    fonts[str(name)] = {
        "map": parse_tounicode(fobj["/ToUnicode"].get_data()),
        "w": parse_widths(fobj),
    }

walker = Walker(page.get_contents().get_data(), fonts)
walker.run()
blocks = walker.blocks_list()


def block_width(b):
    return sum(fonts[b["font"]]["w"].get(int.from_bytes(g["data"], "big"), 1000.0)
               for g in b["glyphs"]) / 1000.0 * b["size"]


lines: dict = {}
for b in blocks:
    if not b["text"].strip():
        continue
    lines.setdefault((b["ctm"], round(b["py"], 1)), []).append(b)

overlaps = 0
for key, items in lines.items():
    items.sort(key=lambda b: b["x"])
    for a, c in zip(items, items[1:]):
        gap = c["x"] - (a["x"] + block_width(a))
        if gap < -0.6:            # kerning may make this a hair negative
            overlaps += 1
            print(f"  OVERLAP {a['text'][:20]!r} + {c['text'][:20]!r} gap={gap:.3f}")

print(f"lines: {len(lines)}, overlaps: {overlaps}")
if overlaps:
    failures.append(f"{overlaps} glyph overlaps")

# title column must stop well before the date column
title_line = None
for key, items in lines.items():
    if any(b["text"] == "Housing" and b["font"] == "/F4" for b in items):
        title_line = sorted(items, key=lambda b: b["x"])
        break
if title_line is None:
    failures.append("title line not found")
else:
    words = [b for b in title_line if b["text"].strip()]
    print("title line: " + " ".join(b["text"] for b in words))
    end = max(b["x"] + block_width(b) for b in words
              if b["font"] in ("/F4", "/F9"))
    later = [b for b in title_line if b["x"] > end + 1]
    if later:
        nxt = min(later, key=lambda b: b["x"])
        clearance = nxt["x"] - end
        print(f"  title ends x={end:.2f}, next column x={nxt['x']:.2f} "
              f"({nxt['text'][:24]!r}) clearance={clearance:.2f}pt")
        if clearance < 8:
            failures.append(f"only {clearance:.1f}pt before the date column")

# ---------------------------------------------------------------- 4. annotation
uris = []
for a in page.get("/Annots", []):
    obj = a.get_object()
    act = obj.get("/A")
    if act and act.get("/URI"):
        uris.append((str(act["/URI"]), [float(v) for v in obj.get("/Rect", [])]))
for uri, rect in uris:
    print(f"  link {uri:<34} rect={rect}")

if not any(u == "https://stayora.va7.dev" for u, _ in uris):
    failures.append("stayora link annotation missing")
if any("pgpulse" in u for u, _ in uris):
    failures.append("pgpulse link annotation still present")

# ---------------------------------------------------------------- verdict
print()
if failures:
    print("FAIL")
    for f in failures:
        print("  -", f)
    sys.exit(1)
print("ALL CHECKS PASSED")
