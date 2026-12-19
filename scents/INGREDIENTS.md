# Scent ingredient reference

This file is **generated**. Do not edit it by hand.

**Source of truth:** ingredient lists live in `seasons/winter.js`, `fall.js`, `spring.js`, and `summer.js` (the `items` array on each scent).

After you change ingredients, scent names, or Mailchimp fields:

```sh
python3 scripts/build_scent_guide.py
python3 scripts/build-labels.py
```

That refreshes this guide, pouch labels, and `labels/scents.json`.

| Season | Scent | In the pouch (`items`) | Scent notes (site) | Mailchimp field |
| --- | --- | --- | --- | --- |
| Winter | **Cranberry Orange** | Orange slices, Cranberries, Cinnamon sticks, Whole cloves | Orange zest, Cranberry, Cinnamon, clove | `group[23951][1]` |
| Winter | **Spiced Cider** | Apple slices, Orange slices, Cinnamon sticks, Cloves, Star anise | Apple, Orange, Cinnamon, clove | `group[23951][2]` |
| Fall | **Pumpkin Spice** | Orange peel, Cinnamon sticks, Whole cloves, Dried ginger, Nutmeg | Orange peel, Ginger, Cinnamon, nutmeg | `group[23952][4]` |
| Fall | **Orchard Pear** | Pear slices, Vanilla bean, Cinnamon sticks, Orange peel | Orange peel, Pear, Vanilla, cinnamon | `group[23952][8]` |
| Spring | **Lemon Lavender** | Lemon slices, Lavender buds, Rosemary | Lemon, Lavender, Rosemary | `group[23953][16]` |
| Spring | **Rose Citrus** | Rose petals, Orange or grapefruit peel, Vanilla bean | Citrus peel, Rose, Vanilla | `group[23953][32]` |
| Summer | **Peach Ginger** | Dried peach, Dried ginger, Mint | Mint, Peach, Ginger | `group[23954][64]` |
| Summer | **Berry Mint** | Dried berries, Mint, Lemon slices | Mint, Berries, Lemon | `group[23954][128]` |

## Quick list (for packing)

- **Cranberry Orange** (Winter): Orange slices, Cranberries, Cinnamon sticks, Whole cloves
- **Spiced Cider** (Winter): Apple slices, Orange slices, Cinnamon sticks, Cloves, Star anise
- **Pumpkin Spice** (Fall): Orange peel, Cinnamon sticks, Whole cloves, Dried ginger, Nutmeg
- **Orchard Pear** (Fall): Pear slices, Vanilla bean, Cinnamon sticks, Orange peel
- **Lemon Lavender** (Spring): Lemon slices, Lavender buds, Rosemary
- **Rose Citrus** (Spring): Rose petals, Orange or grapefruit peel, Vanilla bean
- **Peach Ginger** (Summer): Dried peach, Dried ginger, Mint
- **Berry Mint** (Summer): Dried berries, Mint, Lemon slices
