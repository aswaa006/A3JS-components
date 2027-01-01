#!/usr/bin/env python3
"""Deterministic search CLI for registry/registry.json."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = REPO_ROOT / "registry" / "registry.json"


def discover_components(
    query: str = "",
    category: str = "",
    registry_path: Path = DEFAULT_REGISTRY,
) -> list[dict[str, Any]]:
    data = json.loads(registry_path.read_text(encoding="utf-8"))
    components: list[dict[str, Any]] = data.get("components", [])

    q = query.strip().lower()
    cat = category.strip().lower()
    tokens = [t for t in q.split() if t]

    scored: list[tuple[int, dict[str, Any]]] = []
    for comp in components:
        comp_cat = str(comp.get("category", "")).lower()
        if cat and comp_cat != cat and not comp_cat.startswith(f"{cat}/"):
            continue

        if not tokens:
            scored.append((1, comp))
            continue

        comp_id = str(comp.get("id", "")).lower()
        name = str(comp.get("name", "")).lower()
        desc = str(comp.get("description", "")).lower()
        features = " ".join(str(f).lower() for f in comp.get("features", []))
        haystack = f"{comp_id} {name} {comp_cat} {desc} {features}"

        if not all(tok in haystack for tok in tokens):
            continue

        score = 0
        for tok in tokens:
            if tok == comp_id:
                score += 10
            elif tok in comp_id or tok in name:
                score += 5
            elif tok in features:
                score += 3
            else:
                score += 1
        scored.append((score, comp))

    scored.sort(key=lambda item: (-item[0], str(item[1].get("id", ""))))
    return [item[1] for item in scored]


def main() -> int:
    parser = argparse.ArgumentParser(description="Search registry/registry.json for reusable components.")
    parser.add_argument("--query", "-q", default="", help="Keyword(s) to match.")
    parser.add_argument("--category", "-c", default="", help="Category or subcategory prefix.")
    parser.add_argument("--registry", default=str(DEFAULT_REGISTRY), help="Path to registry.json.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args()

    matches = discover_components(args.query, args.category, Path(args.registry))
    if args.json:
        print(json.dumps({"count": len(matches), "components": matches}, indent=2))
    else:
        print(f"Found {len(matches)} component(s):")
        for comp in matches:
            print(f"  - {comp.get('id')} [{comp.get('category')}]: {comp.get('name')} ({comp.get('entrypoint')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
