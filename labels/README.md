# Pouch back labels

Printable labels for **ClearBags ZBGW4H**-style pouches (clear front, **white back**). Each file is **6" × 9"** at 300 dpi — sized to cover most of the white back panel. Layout includes the **horizontal LS logo**, tagline, ingredients, a pointer to the **in-pouch card** and **littlesimmerco.com/#how** for simmer steps, **reuse (2–3 simmers)**, and safety/footer lines.

## Build

After you change a scent name or ingredient list in `seasons/*.js`:

```sh
python3 scripts/build-labels.py
```

PNG files are written to `labels/pouch-back/`. Open `labels/preview.html` in a browser to review all eight scents. For a full ingredient table across all seasons, see **`../scents/index.html`** (live: **littlesimmerco.com/scents/**) or `../scents/INGREDIENTS.md`.

## Before you sell

1. **Weigh** one filled pouch per scent and write the **net weight** on the label (the PNG has a placeholder line).
2. Add your **business name and address** on the label (replace the placeholder reminder at the bottom). Many sellers use a P.O. box or registered home kitchen address depending on state rules.
3. Print on **matte white adhesive** sheets or **waterproof label** stock, or send the PNGs to a label printer (Sticker Mule, Avery WePrint, etc.).

## Files

| File | Scent |
|------|--------|
| `cranberry-orange.png` | Winter — Cranberry Orange |
| `spiced-cider.png` | Winter — Spiced Cider |
| `pumpkin-spice.png` | Fall — Pumpkin Spice |
| `orchard-pear.png` | Fall — Orchard Pear |
| `lemon-lavender.png` | Spring — Lemon Lavender |
| `rose-citrus.png` | Spring — Rose Citrus |
| `peach-ginger.png` | Summer — Peach Ginger |
| `berry-mint.png` | Summer — Berry Mint |

Ingredients match the website copy in each season pack. If you change an ingredient in Mailchimp or on the site, update the season file and rebuild.