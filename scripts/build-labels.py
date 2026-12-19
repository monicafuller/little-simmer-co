#!/usr/bin/env python3
"""Build printable pouch-back labels (PNG + SVG) for every scent in seasons/*.js."""
import re
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SEASONS = ROOT / "seasons"
OUT = ROOT / "labels" / "pouch-back"
LOGO = ROOT / "brand" / "logo-horizontal-light.png"
FONT_DIR = Path("/tmp/ls-fonts")

W, H = 1800, 2700  # 6" x 9" at 300 dpi
MARGIN = 120
ACCENT_H = 24


def load_fonts():
    display = FONT_DIR / "CormorantGaramond-Medium.ttf"
    body = FONT_DIR / "SourceSans3-Regular.ttf"
    body_sm = FONT_DIR / "SourceSans3-Regular.ttf"
    bold = FONT_DIR / "SourceSans3-SemiBold.ttf"
    italic = FONT_DIR / "CormorantGaramond-Italic.ttf"
    if not display.exists():
        display = body
    if not italic.exists():
        italic = display
    return (
        ImageFont.truetype(str(display), 92),
        ImageFont.truetype(str(italic), 40),
        ImageFont.truetype(str(body), 38),
        ImageFont.truetype(str(body_sm), 32),
        ImageFont.truetype(str(bold), 34),
    )


def paste_logo(img: Image.Image) -> int:
    """Return y offset below the branding block."""
    if not LOGO.exists():
        return MARGIN + 20
    logo = Image.open(LOGO).convert("RGBA")
    max_w = W - 2 * MARGIN
    scale = min(1.0, max_w / logo.width, 200 / logo.height)
    nw, nh = int(logo.width * scale), int(logo.height * scale)
    logo = logo.resize((nw, nh), Image.Resampling.LANCZOS)
    x = (W - nw) // 2
    y = MARGIN + 8
    layer = img.convert("RGBA")
    layer.paste(logo, (x, y), logo)
    img.paste(layer.convert("RGB"))
    return y + nh + 36


def parse_scents(path: Path):
    text = path.read_text(encoding="utf-8")
    season_m = re.search(r'name:\s*"([^"]+)"', text)
    season = season_m.group(1) if season_m else path.stem
    scents = []
    for block in re.finditer(r"\{[^{}]*id:\s*\"([^\"]+)\"[^{}]*\}", text, re.DOTALL):
        chunk = block.group(0)
        if "mc:" not in chunk or "name:" not in chunk:
            continue

        def g(key):
            m = re.search(rf'{key}:\s*"([^"]*)"', chunk)
            return m.group(1) if m else ""

        items_m = re.search(r"items:\s*\[([^\]]+)\]", chunk)
        items = []
        if items_m:
            items = re.findall(r'"([^"]*)"', items_m.group(1))
        scents.append(
            {
                "id": g("id"),
                "name": g("name"),
                "season": season,
                "desc": g("desc"),
                "color": g("color") or "#7A3040",
                "items": items,
            }
        )
    return scents


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def hex_rgb(code: str):
    code = code.lstrip("#")
    return tuple(int(code[i : i + 2], 16) for i in (0, 2, 4))


def text_centered(draw, y: float, text: str, font, fill, line_gap: int) -> float:
    tw = draw.textlength(text, font=font)
    draw.text(((W - tw) / 2, y), text, font=font, fill=fill)
    return y + line_gap


def wrap_centered(
    draw, y: float, text: str, font, fill, width: int, line_gap: int
) -> float:
    for line in textwrap.wrap(text, width=width):
        tw = draw.textlength(line, font=font)
        draw.text(((W - tw) / 2, y), line, font=font, fill=fill)
        y += line_gap
    return y


def text_centered_one(
    draw, y: float, text: str, font, font_alt, fill, line_gap: int
) -> float:
    """Single centered line; uses alternate (usually smaller) font if needed."""
    max_w = W - 2 * MARGIN
    f = font
    if draw.textlength(text, font=f) > max_w:
        f = font_alt
    tw = draw.textlength(text, font=f)
    draw.text(((W - tw) / 2, y), text, font=f, fill=fill)
    return y + line_gap


def draw_label(s: dict, fonts) -> Image.Image:
    f_title, f_tag, f_body, f_sm, f_bold = fonts
    paper = (251, 248, 243)
    ink = (43, 38, 34)
    mute = (111, 103, 95)

    img = Image.new("RGB", (W, H), paper)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, ACCENT_H), fill=hex_rgb(s["color"]))
    draw.rectangle((0, ACCENT_H, W, ACCENT_H + 6), fill=hex_rgb(s["color"]))

    y = paste_logo(img)
    draw = ImageDraw.Draw(img)
    y = text_centered_one(
        draw,
        y,
        "Small-batch simmer pot mixes · hand-layered just for you",
        f_tag,
        f_sm,
        mute,
        58,
    )
    y = text_centered(draw, y, s["name"], f_title, ink, 118)
    y += 32
    y = text_centered(
        draw, y, s["season"].upper() + " · SIMMER POUCH", f_bold, mute, 58
    )

    draw.line((MARGIN, y, W - MARGIN, y), fill=(217, 208, 196), width=2)
    y += 44

    y = text_centered(draw, y, "Ingredients", f_bold, ink, 52)
    ing = ", ".join(s["items"]) if s["items"] else s["desc"]
    y = text_centered_one(draw, y, ing, f_body, f_sm, ink, 48)
    y += 30

    y = text_centered(draw, y, "Net weight", f_bold, ink, 52)
    y = text_centered_one(
        draw,
        y,
        "_____ oz (_____ g) — fill in after you weigh one filled pouch",
        f_sm,
        f_sm,
        mute,
        40,
    )
    y += 40

    y = text_centered(draw, y, "How to simmer", f_bold, ink, 52)
    steps = [
        "1. Empty the full pouch into a saucepan or stockpot.",
        "2. Fill the pot about two-thirds with water.",
        "3. Simmer gently on low heat; add water as needed.",
        "4. Stay nearby—never let the pot boil dry.",
    ]
    for step in steps:
        y = text_centered_one(draw, y, step, f_body, f_sm, ink, 44)
    y += 28

    y = text_centered(draw, y, "Simmer again (2–3 times)", f_bold, ink, 48)
    reuse = (
        "When you are finished, let the pot cool, cover it, and refrigerate. "
        "When you want more scent, add fresh water and simmer gently again. "
        "Most mixes are lovely for 2–3 simmer sessions."
    )
    y = wrap_centered(draw, y, reuse, f_body, ink, 50, 44)
    y += 28

    draw.line((MARGIN, y, W - MARGIN, y), fill=(217, 208, 196), width=2)
    y += 48
    y = text_centered_one(
        draw,
        y,
        "For home fragrance only. Not for consumption. Keep out of reach of children and pets.",
        f_sm,
        f_sm,
        mute,
        42,
    )
    y += 24

    footer_y = H - MARGIN - 130
    text_centered(
        draw, footer_y, "littlesimmerco.com  ·  @littlesimmerco", f_sm, mute, 42
    )
    text_centered(
        draw,
        footer_y + 42,
        "Questions: monicapaigefuller@gmail.com",
        f_sm,
        mute,
        42,
    )
    text_centered_one(
        draw,
        footer_y + 84,
        "Add your business address here before selling (required on food packaging).",
        f_sm,
        f_sm,
        mute,
        42,
    )
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    fonts = load_fonts()
    seen = {}
    for path in sorted(SEASONS.glob("*.js")):
        for scent in parse_scents(path):
            key = slug(scent["name"])
            if key in seen:
                continue
            seen[key] = scent
            img = draw_label(scent, fonts)
            out = OUT / f"{key}.png"
            img.save(out, "PNG", optimize=True)
            print(out.relative_to(ROOT))

    manifest = ROOT / "labels" / "scents.json"
    import json

    manifest.write_text(json.dumps(list(seen.values()), indent=2) + "\n", encoding="utf-8")
    print(manifest.relative_to(ROOT))


if __name__ == "__main__":
    main()