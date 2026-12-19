"""Parse scent definitions from seasons/*.js (source of truth for ingredients)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEASONS = ROOT / "seasons"
SEASON_ORDER = ("winter", "fall", "spring", "summer")


def _field(chunk: str, key: str) -> str:
    m = re.search(rf'{key}:\s*"([^"]*)"', chunk)
    return m.group(1) if m else ""


def _string_list(chunk: str, key: str) -> list[str]:
    m = re.search(rf"{key}:\s*\[([^\]]+)\]", chunk)
    if not m:
        return []
    return re.findall(r'"([^"]*)"', m.group(1))


def parse_season_file(path: Path) -> tuple[str, str, list[dict]]:
    text = path.read_text(encoding="utf-8")
    season_id_m = re.search(r'\bid:\s*"([^"]+)"', text)
    season_id = season_id_m.group(1) if season_id_m else path.stem
    season_name_m = re.search(r'\bname:\s*"([^"]+)"', text)
    season_name = season_name_m.group(1) if season_name_m else season_id.title()

    scents: list[dict] = []
    for block in re.finditer(r"\{[^{}]*id:\s*\"([^\"]+)\"[^{}]*\}", text, re.DOTALL):
        chunk = block.group(0)
        if "name:" not in chunk:
            continue
        scents.append(
            {
                "id": _field(chunk, "id"),
                "name": _field(chunk, "name"),
                "seasonId": season_id,
                "season": season_name,
                "desc": _field(chunk, "desc"),
                "mc": _field(chunk, "mc"),
                "items": _string_list(chunk, "items"),
                "notes": _string_list(chunk, "notes"),
                "color": _field(chunk, "color") or "#7A3040",
            }
        )
    return season_id, season_name, scents


def load_scents_by_season() -> dict[str, list[dict]]:
    by_season: dict[str, list[dict]] = {}
    for path in sorted(SEASONS.glob("*.js")):
        season_id, _, scents = parse_season_file(path)
        by_season[season_id] = scents
    return by_season


def load_all_scents() -> list[dict]:
    by_season = load_scents_by_season()
    ordered: list[dict] = []
    for sid in SEASON_ORDER:
        ordered.extend(by_season.get(sid, []))
    for sid, scents in by_season.items():
        if sid not in SEASON_ORDER:
            ordered.extend(scents)
    return ordered


def slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def product_sku(season_id: str, scent_id: str) -> str:
    code = season_id[:3].upper()
    return f"LS-{code}-{scent_id}"