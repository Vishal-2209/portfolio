"""Generate square, white-background icon tiles for the /projects list.

Trims the flat background around each project logo, centres the glyph on a
white square canvas, and writes it to static/project_icons/<name>.png.

Run with: python scripts/make_project_icons.py
"""

from pathlib import Path

from PIL import Image

STATIC = Path(__file__).resolve().parent.parent / "static"
OUT_DIR = STATIC / "project_icons"

SIZE = 256
PADDING = 32          # white margin around the cropped glyph
THRESHOLD = 28        # per-channel distance from the background colour

SOURCES = {
    "lawprix": "law-prix-logo.png",
    "stayora": "stayora-logo.png",
    "nexus": "nexus-logo.png",
}


def background_colour(img: Image.Image) -> tuple:
    """Sample the four corners; they are almost always flat background."""
    px = img.load()
    w, h = img.size
    corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    return tuple(sum(c[i] for c in corners) // len(corners) for i in range(3))


def trim_background(img: Image.Image) -> Image.Image:
    """Crop away the flat background border, keeping only the glyph."""
    rgb = img.convert("RGB")
    bg = background_colour(rgb)
    px = rgb.load()
    w, h = rgb.size

    left, top, right, bottom = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > THRESHOLD:
                if x < left:
                    left = x
                if x > right:
                    right = x
                if y < top:
                    top = y
                if y > bottom:
                    bottom = y

    if right <= left or bottom <= top:
        return rgb
    return rgb.crop((left, top, right + 1, bottom + 1))


def make_icon(src: Path, dst: Path) -> None:
    glyph = trim_background(Image.open(src))

    box = SIZE - PADDING * 2
    ratio = min(box / glyph.width, box / glyph.height)
    glyph = glyph.resize(
        (max(1, round(glyph.width * ratio)), max(1, round(glyph.height * ratio))),
        Image.LANCZOS,
    )

    canvas = Image.new("RGB", (SIZE, SIZE), (255, 255, 255))
    canvas.paste(glyph, ((SIZE - glyph.width) // 2, (SIZE - glyph.height) // 2))
    canvas.save(dst, "PNG", optimize=True)
    print(f"  [OK] {src.name} -> {dst.relative_to(STATIC)}  glyph={glyph.size}")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("=== Project Icons ===")
    for name, filename in SOURCES.items():
        src = STATIC / filename
        if not src.exists():
            print(f"  [SKIP] {filename} not found")
            continue
        make_icon(src, OUT_DIR / f"{name}.png")
    print("Done!")


if __name__ == "__main__":
    main()
