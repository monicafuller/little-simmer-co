#!/usr/bin/env python3
"""Build human + machine-readable scent ingredient reference from seasons/*.js."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from season_scents import (
    ROOT,
    SEASON_ORDER,
    load_all_scents,
    load_scents_by_season,
    product_sku,
    slug,
)

OUT_DIR = ROOT / "scents"
FULFILL = ROOT / "fulfillment"
MD = OUT_DIR / "INGREDIENTS.md"
JSON_OUT = OUT_DIR / "guide.json"
HTML = OUT_DIR / "index.html"


def write_markdown(scents: list[dict]) -> None:
    lines = [
        "# Scent ingredient reference",
        "",
        "This file is **generated**. Do not edit it by hand.",
        "",
        "**Source of truth:** ingredient lists live in `seasons/winter.js`, `fall.js`, `spring.js`, and `summer.js` (the `items` array on each scent).",
        "",
        "After you change ingredients, scent names, or Mailchimp fields:",
        "",
        "```sh",
        "python3 scripts/build_scent_guide.py",
        "python3 scripts/build-labels.py",
        "```",
        "",
        "That refreshes this guide, `fulfillment/` copacker handoffs, pouch labels, and `labels/scents.json`.",
        "",
        "| Season | Scent | In the pouch (`items`) | Scent notes (site) | Mailchimp field |",
        "| --- | --- | --- | --- | --- |",
    ]
    for s in scents:
        items = ", ".join(s["items"]) if s["items"] else "—"
        notes = ", ".join(s["notes"]) if s["notes"] else "—"
        mc = s["mc"] or "—"
        lines.append(
            f"| {s['season']} | **{s['name']}** | {items} | {notes} | `{mc}` |"
        )
    lines.extend(
        [
            "",
            "## Quick list (for packing)",
            "",
        ]
    )
    for s in scents:
        items = ", ".join(s["items"])
        lines.append(f"- **{s['name']}** ({s['season']}): {items}")
    lines.append("")
    MD.write_text("\n".join(lines), encoding="utf-8")


def write_json(scents: list[dict]) -> None:
    payload = {
        "updatedFrom": "seasons/*.js",
        "scentCount": len(scents),
        "scents": [
            {
                **s,
                "slug": slug(s["name"]),
                "sku": product_sku(s["seasonId"], s["id"]),
                "labelPng": f"labels/pouch-back/{slug(s['name'])}.png",
            }
            for s in scents
        ],
    }
    JSON_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


PACKAGING_LINES = [
    "- **Pouch:** clear front, white back stand-up (e.g. ClearBags ZBGW4H).",
    "- **Back label:** 6×9\" matte adhesive, file in `labels/pouch-back/` (white back of pouch).",
    "- **Insert:** instruction card with simmer steps and **littlesimmerco.com/#how**.",
    "- **Suggested retail:** $15 per pouch.",
    "- **Fragrance only:** not for consumption; label includes safety line.",
]


def write_copacker_handoffs(scents: list[dict]) -> None:
    FULFILL.mkdir(parents=True, exist_ok=True)
    csv_path = FULFILL / "copacker-all-scents.csv"
    by_season = load_scents_by_season()

    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "season",
                "season_id",
                "scent",
                "scent_id",
                "sku",
                "items",
                "label_png",
                "mailchimp_field",
            ]
        )
        for s in scents:
            w.writerow(
                [
                    s["season"],
                    s["seasonId"],
                    s["name"],
                    s["id"],
                    product_sku(s["seasonId"], s["id"]),
                    "; ".join(s["items"]),
                    f"labels/pouch-back/{slug(s['name'])}.png",
                    s.get("mc") or "",
                ]
            )

    for season_id in SEASON_ORDER:
        season_scents = by_season.get(season_id, [])
        if not season_scents:
            continue
        season_name = season_scents[0]["season"]
        lines = [
            f"# {season_name} collection — production handoff",
            "",
            "This file is **generated** from `seasons/"
            + f"{season_id}.js"
            + "`. Edit that season pack, then run `python3 scripts/build_scent_guide.py`.",
            "",
            "## Packaging (every scent this season)",
            "",
            *PACKAGING_LINES,
            "",
            "## Products",
            "",
        ]
        for s in season_scents:
            sku = product_sku(season_id, s["id"])
            label = f"labels/pouch-back/{slug(s['name'])}.png"
            items = ", ".join(s["items"])
            lines.extend(
                [
                    f"### {s['name']} (`{sku}`)",
                    "",
                    f"**In the pouch:** {items}",
                    "",
                    f"**Website description:** {s['desc']}",
                    "",
                    f"**Back label file:** `{label}`",
                    "",
                    "**Net weight per pouch:** _____ oz (_____ g) — fill in after you weigh a filled pouch.",
                    "",
                    "**Layer order & approximate amount per pouch (fill in for your copacker):**",
                    "",
                    "- ",
                    "- ",
                    "- ",
                    "",
                ]
            )
        lines.append("")
        out = FULFILL / f"season-{season_id}.md"
        out.write_text("\n".join(lines), encoding="utf-8")


def write_html() -> None:
    HTML.write_text(
        """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Little Simmer Co. · scent ingredients</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet">
<style>
  :root { --paper:#F4EFE7; --cream:#FBF8F3; --ink:#2B2622; --mute:#6F675F; --stone:#D9D0C4; }
  body { margin: 0; background: var(--paper); color: var(--ink); font-family: "Source Sans 3", system-ui, sans-serif; line-height: 1.55; }
  .wrap { width: min(960px, calc(100% - 40px)); margin: 0 auto; padding: 40px 0 64px; }
  h1 { font-family: "Cormorant Garamond", Georgia, serif; font-size: 2.4rem; font-weight: 500; margin: 0 0 8px; }
  .lede { color: var(--mute); max-width: 36rem; margin: 0 0 28px; }
  a { color: var(--ink); }
  table { width: 100%; border-collapse: collapse; background: var(--cream); border: 1px solid var(--stone); font-size: 0.95rem; }
  th, td { text-align: left; vertical-align: top; padding: 14px 16px; border-bottom: 1px solid var(--stone); }
  th { font-size: 0.72rem; letter-spacing: 0.14em; text-transform: uppercase; font-weight: 600; color: var(--mute); background: rgba(251,248,243,.6); }
  tr:last-child td { border-bottom: 0; }
  .season { font-weight: 600; white-space: nowrap; }
  .name { font-family: "Cormorant Garamond", Georgia, serif; font-size: 1.25rem; font-weight: 500; }
  .swatch { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 6px; vertical-align: middle; }
  .pack { margin-top: 48px; }
  .pack h2 { font-family: "Cormorant Garamond", Georgia, serif; font-size: 1.6rem; font-weight: 500; margin: 0 0 16px; }
  .pack ul { margin: 0; padding-left: 1.2rem; }
  .pack li { margin-bottom: 10px; }
  .fine { margin-top: 32px; font-size: 0.88rem; color: var(--mute); }
  @media (max-width: 720px) {
    table, thead, tbody, th, td, tr { display: block; }
    thead { display: none; }
    tr { border-bottom: 1px solid var(--stone); padding: 12px 0; }
    td { border: 0; padding: 4px 16px; }
    td::before { content: attr(data-label); display: block; font-size: 0.7rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--mute); font-weight: 600; margin-bottom: 2px; }
  }
</style>
</head>
<body>
<div class="wrap">
  <h1>Scent ingredients</h1>
  <p class="lede">Every scent and what goes in the pouch. Data comes from the same season files that power the website and labels. Bookmark this when you are packing or updating a recipe.</p>
  <table id="table" aria-label="Scent ingredients"></table>
  <section class="pack">
    <h2>Packing checklist</h2>
    <ul id="pack"></ul>
  </section>
  <p class="fine">Edit <code>seasons/*.js</code>, then run <code>python3 scripts/build_scent_guide.py</code> and <code>python3 scripts/build-labels.py</code>. <a href="/">Back to site</a> · <a href="/labels/preview.html">Label preview</a></p>
</div>
<script>
fetch("guide.json").then(function (r) { return r.json(); }).then(function (data) {
  var scents = data.scents;
  var rows = scents.map(function (s) {
    var items = (s.items || []).join(", ");
    var notes = (s.notes || []).join(", ") || "—";
    return "<tr>"
      + "<td class=\\"season\\" data-label=\\"Season\\"><span class=\\"swatch\\" style=\\"background:" + s.color + "\\"></span>" + s.season + "</td>"
      + "<td class=\\"name\\" data-label=\\"Scent\\">" + s.name + "</td>"
      + "<td data-label=\\"In the pouch\\"><strong>" + items + "</strong></td>"
      + "<td data-label=\\"Scent notes\\">" + notes + "</td>"
      + "<td data-label=\\"Mailchimp\\"><code>" + (s.mc || "—") + "</code></td>"
      + "</tr>";
  }).join("");
  document.getElementById("table").innerHTML =
    "<thead><tr><th>Season</th><th>Scent</th><th>In the pouch</th><th>Scent notes (site)</th><th>Mailchimp</th></tr></thead><tbody>" + rows + "</tbody>";
  document.getElementById("pack").innerHTML = scents.map(function (s) {
    return "<li><strong>" + s.name + "</strong> (" + s.season + "): " + (s.items || []).join(", ") + "</li>";
  }).join("");
}).catch(function () {
  document.querySelector(".lede").textContent = "Could not load guide.json. Run build-scent-guide.py from the repo.";
});
</script>
</body>
</html>
""",
        encoding="utf-8",
    )


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    scents = load_all_scents()
    write_markdown(scents)
    write_json(scents)
    write_copacker_handoffs(scents)
    write_html()
    paths = [MD, JSON_OUT, HTML, FULFILL / "copacker-all-scents.csv"]
    paths.extend(FULFILL / f"season-{sid}.md" for sid in SEASON_ORDER)
    for p in paths:
        if p.exists():
            print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()