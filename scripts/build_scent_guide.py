#!/usr/bin/env python3
"""Build human + machine-readable scent ingredient reference from seasons/*.js."""
from __future__ import annotations

import json
from pathlib import Path

from season_scents import ROOT, load_all_scents, slug

OUT_DIR = ROOT / "scents"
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
        "That refreshes this guide, pouch labels, and `labels/scents.json`.",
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
        "scents": [{**s, "slug": slug(s["name"])} for s in scents],
    }
    JSON_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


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
    write_html()
    for p in (MD, JSON_OUT, HTML):
        print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()