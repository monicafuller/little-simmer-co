# Fulfillment & copacker handoffs

Files here help you (or a copacker) pack the **right ingredients into the right pouch** every season.

## Source of truth

Recipes live in `seasons/winter.js`, `fall.js`, `spring.js`, and `summer.js` — the `items` array on each scent. The website, pouch labels, and everything below are generated from those files.

## Regenerate after any recipe change

```sh
python3 scripts/build_scent_guide.py
python3 scripts/build-labels.py
```

## Files

| File | Use |
| --- | --- |
| `copacker-all-scents.csv` | All 8 SKUs in one spreadsheet — email to a copacker or open in Google Sheets |
| `season-winter.md` (etc.) | One handoff per season: packaging notes + each active scent, with space to fill in **weights** and **layer order** |
| [littlesimmerco.com/scents/](https://littlesimmerco.com/scents/) | Quick ingredient lookup in the browser |

Each product has a stable **SKU** like `LS-WIN-cranberry` (season code + scent id).

## When you start a new season on the website

1. Edit recipes in `seasons/<season>.js` if needed.
2. Run `python3 scripts/build_scent_guide.py` and `python3 scripts/build-labels.py` (or ask your agent to).
3. Fill in **net weight** and **layer order** on `fulfillment/season-<season>.md` for whoever is packing.
4. Print the two back labels from `labels/pouch-back/` for that season.
5. Run `./start-season.sh <season>` to switch the live homepage.
6. Commit `season.js`, `og-image.png`, and any updated fulfillment/label files, then push to `main`.

You only sell **two scents per season** on the site; the handoff for that season lists exactly those two products.