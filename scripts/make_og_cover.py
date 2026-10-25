"""Build the 1200x630 Open Graph / Twitter share card.

Run with: python scripts/make_og_cover.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

STATIC = Path(__file__).resolve().parent.parent / "static"
OUT = STATIC / "og-cover.png"

W, H = 1200, 630
BG = (17, 17, 19)
FONTS = Path("C:/Windows/Fonts")


def font(name: str, size: int):
    return ImageFont.truetype(str(FONTS / name), size)


def cover_crop(img: Image.Image, size: int) -> Image.Image:
    ratio = max(size / img.width, size / img.height)
    img = img.resize((round(img.width * ratio), round(img.height * ratio)), Image.LANCZOS)
    left = (img.width - size) // 2
    top = (img.height - size) // 2
    return img.crop((left, top, left + size, top + size))


def rounded_mask(size: int, radius: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size, size], radius=radius, fill=255)
    return mask


def main() -> None:
    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)

    # faint grid so the card matches the site's texture
    for x in range(0, W, 32):
        draw.line([(x, 0), (x, H)], fill=(24, 24, 27), width=1)
    for y in range(0, H, 32):
        draw.line([(0, y), (W, y)], fill=(24, 24, 27), width=1)

    # avatar, cover-cropped square with rounded corners
    avatar_size = 400
    avatar = cover_crop(Image.open(STATIC / "vishal-aidasani-image.png").convert("RGB"), avatar_size)
    avatar.putalpha(rounded_mask(avatar_size, 56))
    canvas.paste(avatar, (88, (H - avatar_size) // 2), avatar)

    x = 570
    draw.text((x, 150), "Vishal Aidasani", font=font("segoeuib.ttf", 68), fill=(255, 255, 255))

    draw.text(
        (x, 250),
        "Full-Stack Python Developer\n& Agentic AI Engineer",
        font=font("segoeui.ttf", 34),
        fill=(161, 161, 170),
        spacing=10,
    )

    draw.line([(x, 384), (x + 260, 384)], fill=(63, 63, 70), width=2)

    draw.text(
        (x, 414),
        "Django  ·  React  ·  LangGraph  ·  CrewAI",
        font=font("segoeuib.ttf", 26),
        fill=(228, 228, 231),
    )

    draw.ellipse([x, 486, x + 12, 498], fill=(52, 211, 153))
    draw.text((x + 26, 480), "va7.dev  ·  Available worldwide", font=font("segoeui.ttf", 24), fill=(113, 113, 122))

    canvas.save(OUT, "PNG", optimize=True)
    print(f"[OK] {OUT.name} -> {Image.open(OUT).size}")


if __name__ == "__main__":
    main()
