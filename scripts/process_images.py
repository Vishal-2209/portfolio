"""
One-time image processing script for portfolio assets.
Run with: python scripts/process_images.py
"""

from pathlib import Path
from PIL import Image

STATIC = Path(__file__).resolve().parent.parent / "static"


def auto_crop_logo(img: Image.Image) -> Image.Image:
    """Crop transparent/white borders from a logo, then trim to icon-only if wider than tall."""
    if img.mode != "RGBA":
        img = img.convert("RGBA")

    bbox = img.getbbox()
    if bbox:
        img = img.crop(bbox)

    w, h = img.size
    if w > h * 1.8:
        img = img.crop((0, 0, int(h * 1.2), h))

    return img


def process_company_logos():
    logos_dir = STATIC / "company logos"
    mapping = {
        "atodya-logo.png": "atodya-logo-cropped.png",
        "cargar-logo-black.png": "cargar-logo-cropped.png",
        "merutechnosoft_dark.webp": "meru-logo-cropped.png",
    }
    for src_name, dst_name in mapping.items():
        src = logos_dir / src_name
        dst = logos_dir / dst_name
        if not src.exists():
            print(f"  [SKIP] {src} not found")
            continue
        img = Image.open(src)
        img = auto_crop_logo(img)
        img.save(dst, "PNG", optimize=True)
        print(f"  [OK] {src_name} -> {dst_name}  ({img.size[0]}x{img.size[1]})")


def process_project_thumbnails():
    images_dir = STATIC / "project images"
    for src in images_dir.glob("*.png"):
        if "-thumb" in src.name:
            continue
        dst = src.with_suffix(".webp").with_name(src.stem + "-thumb.webp")
        img = Image.open(src)
        target_w = 800
        ratio = target_w / img.width
        target_h = int(img.height * ratio)
        img = img.resize((target_w, target_h), Image.LANCZOS)
        img.save(dst, "WEBP", quality=82)
        print(f"  [OK] {src.name} -> {dst.name}  ({target_w}x{target_h})")


def process_cropped_previews(items_dir: Path, suffix: str = "-thumb.webp", top_pct: float = 0.6):
    for src in sorted(items_dir.iterdir()):
        if src.suffix.lower() not in (".png", ".jpg", ".jpeg"):
            continue
        if "-thumb" in src.name:
            continue
        dst = items_dir / f"{src.stem}{suffix}"
        img = Image.open(src)
        w, h = img.size
        crop_h = int(h * top_pct)
        img = img.crop((0, 0, w, crop_h))
        img.save(dst, "WEBP", quality=80)
        print(f"  [OK] {src.name} -> {dst.name}  ({w}x{crop_h})")


def main():
    print("=== Company Logos ===")
    process_company_logos()

    print("\n=== Project Thumbnails ===")
    process_project_thumbnails()

    print("\n=== Certificate Thumbnails (top 60%) ===")
    process_cropped_previews(STATIC / "certificates")

    print("\n=== Blog Thumbnails (top 60%) ===")
    process_cropped_previews(STATIC / "blog thumbnails")

    print("\nDone!")


if __name__ == "__main__":
    main()
