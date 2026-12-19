#!/usr/bin/env python3
"""Build og-image.png from a season.js pack."""
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def parse_season(path: Path):
    text = path.read_text(encoding="utf-8")

    def grab(key):
        m = re.search(rf'{key}:\s*"([^"]*)"', text)
        if not m:
            raise SystemExit(f"Could not find {key} in {path}")
        return m.group(1)

    announce = grab("announce")
    accent = grab("accent")
    secondary = re.search(r'secondary:\s*"(#[0-9A-Fa-f]{6})"', text)
    secondary = secondary.group(1) if secondary else accent
    return announce, accent, secondary


def hex_rgb(code: str):
    code = code.lstrip("#")
    return tuple(int(code[i : i + 2], 16) for i in (0, 2, 4))


def main():
    season_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])
    announce, accent, secondary = parse_season(season_path)
    paper = (244, 239, 231)

    og = Image.new("RGB", (1200, 630), paper)
    draw = ImageDraw.Draw(og)
    draw.rectangle((0, 0, 18, 630), fill=hex_rgb(accent))
    draw.rectangle((1182, 0, 1200, 630), fill=hex_rgb(secondary))

    logo_path = season_path.parent / "brand" / "logo-primary-light.png"
    if logo_path.exists():
        logo = Image.open(logo_path).convert("RGBA")
        logo.thumbnail((420, 280), Image.Resampling.LANCZOS)
        og.paste(logo, ((1200 - logo.width) // 2, 110), logo)

    font_candidates = [
        "/tmp/ls-fonts/SourceSans3-Regular.ttf",
        str(Path.home() / ".local/share/fonts/SourceSans3-Regular.ttf"),
    ]
    font = None
    for candidate in font_candidates:
        if Path(candidate).exists():
            font = ImageFont.truetype(candidate, 28)
            break
    if font is None:
        font = ImageFont.load_default()

    line = announce.rstrip(".")
    bbox = draw.textbbox((0, 0), line, font=font)
    draw.text(
        ((1200 - (bbox[2] - bbox[0])) / 2, 470),
        line,
        font=font,
        fill=hex_rgb(accent),
    )
    og.save(out_path, "PNG")


if __name__ == "__main__":
    main()