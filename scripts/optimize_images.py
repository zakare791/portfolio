#!/usr/bin/env python3
"""Erzeugt aus Originalbildern WebP-Varianten und ein Vorschaubild für soziale Netzwerke.

Nutzung (im Projektordner):
    pip install pillow
    python3 scripts/optimize_images.py

Originale:  assets/img/originals/  (jpg, png, tif, webp)
Ausgabe:    assets/img/<name>-480.webp, -960.webp, -1600.webp (nie größer als das Original)
            assets/img/<name>-og.jpg   (1200x630, für Link-Vorschauen)
            _data/images.json          (Breiten und Maße für srcset und width/height)

Im Inhalt gibst du nur den Namen ohne Endung an, z. B. thumb: /assets/img/mein-film
Dateinamen dürfen keine Punkte und Leerzeichen enthalten.
"""
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow fehlt. Installation: pip install pillow")

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "img" / "originals"
OUT = ROOT / "assets" / "img"
DATA = ROOT / "_data" / "images.json"
WIDTHS = [480, 960, 1600]
OG_SIZE = (1200, 630)
EXTENSIONS = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp"}


def is_stale(src, outputs):
    return any(not o.exists() or o.stat().st_mtime < src.stat().st_mtime for o in outputs)


def main():
    if not SRC.is_dir():
        SRC.mkdir(parents=True)
        print(f"Ordner angelegt: {SRC}\nLege dort deine Originalbilder ab und starte das Skript erneut.")
        return

    data = {}
    for src in sorted(SRC.iterdir()):
        if src.suffix.lower() not in EXTENSIONS:
            continue
        stem = src.stem
        if "." in stem or " " in stem:
            print(f"Übersprungen (Punkt oder Leerzeichen im Namen): {src.name}")
            continue

        with Image.open(src) as opened:
            image = ImageOps.exif_transpose(opened)
            ow, oh = image.size
            widths = sorted({min(w, ow) for w in WIDTHS})
            webp_files = [OUT / f"{stem}-{w}.webp" for w in widths]
            og_file = OUT / f"{stem}-og.jpg"

            if is_stale(src, webp_files + [og_file]):
                has_alpha = "A" in image.getbands() or image.mode == "P"
                base = image.convert("RGBA" if has_alpha else "RGB")
                for w, target in zip(widths, webp_files):
                    h = round(oh * w / ow)
                    resized = base if w == ow else base.resize((w, h), Image.LANCZOS)
                    resized.save(target, "WEBP", quality=82, method=6)
                og = ImageOps.fit(image.convert("RGB"), OG_SIZE, Image.LANCZOS)
                og.save(og_file, "JPEG", quality=85, optimize=True, progressive=True)
                print(f"Erzeugt: {stem} ({', '.join(str(w) for w in widths)} px)")
                if ow < OG_SIZE[0]:
                    print(f"  Hinweis: {src.name} ist schmaler als {OG_SIZE[0]} px, das Vorschaubild wirkt unscharf.")
            else:
                print(f"Aktuell: {stem}")

            data[stem] = {
                "widths": widths,
                "width": widths[-1],
                "height": round(oh * widths[-1] / ow),
            }

    DATA.parent.mkdir(exist_ok=True)
    DATA.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(data)} Bild(er) in {DATA.relative_to(ROOT)} eingetragen.")


if __name__ == "__main__":
    main()
