#!/usr/bin/env python3
"""Validate an individual component directory and its component.manifest.json."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schemas" / "manifest.schema.json"
REGISTRY_PATH = REPO_ROOT / "registry" / "registry.json"

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")
FORBIDDEN_PATTERNS = (
    re.compile(r"\beval\s*\("),
    re.compile(r"\bnew\s+Function\s*\("),
    re.compile(r"\bfetch\s*\("),
    re.compile(r"\bXMLHttpRequest\b"),
    re.compile(r"from\s+['\"](node:)?(fs|child_process|http|https|net)['\"]"),
)


class ComponentValidationError(RuntimeError):
    """Raised when a component manifest or source fails validation."""


def validate_manifest(manifest_path: Path, allow_existing_id: bool = False) -> dict:
    if not manifest_path.exists():
        raise ComponentValidationError(f"Manifest not found: {manifest_path}")

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    allowed_categories = set(schema["properties"]["category"]["enum"])
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    for req in schema["required"]:
        if req not in manifest:
            raise ComponentValidationError(f"Missing required manifest field: {req}")

    if manifest["kind"] not in ("a3js.component-manifest", "img2threejs.component-manifest"):
        raise ComponentValidationError(f"Invalid manifest kind: {manifest['kind']!r}")
    if not ID_RE.match(manifest["id"]):
        raise ComponentValidationError(f"Invalid component id: {manifest['id']!r}")
    if manifest["category"] not in allowed_categories:
        raise ComponentValidationError(f"Invalid category: {manifest['category']!r}")
    if not SEMVER_RE.match(manifest["version"]):
        raise ComponentValidationError(f"Invalid version: {manifest['version']!r}")

    author = manifest.get("author", {})
    if not isinstance(author, dict) or not author.get("github_username"):
        raise ComponentValidationError("Author must include github_username.")

    comp_dir = manifest_path.parent
    entrypoint = comp_dir / manifest["entrypoint"]
    if not entrypoint.exists():
        raise ComponentValidationError(f"Entrypoint missing: {entrypoint}")

    for ts_file in comp_dir.rglob("*.ts"):
        text = ts_file.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PATTERNS:
            if pat.search(text):
                raise ComponentValidationError(f"Forbidden API pattern '{pat.pattern}' in {ts_file}")

    if not allow_existing_id and REGISTRY_PATH.exists():
        existing_ids = {c["id"] for c in json.loads(REGISTRY_PATH.read_text(encoding="utf-8")).get("components", [])}
        if manifest["id"] in existing_ids:
            raise ComponentValidationError(f"Component id '{manifest['id']}' already exists in registry.")

    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a component.manifest.json submission.")
    parser.add_argument("manifest", help="Path to component.manifest.json")
    parser.add_argument("--allow-existing-id", action="store_true", help="Allow updating an existing registry ID.")
    args = parser.parse_args()

    manifest = validate_manifest(Path(args.manifest), allow_existing_id=args.allow_existing_id)
    print(f"COMPONENT_OK: {manifest['id']}@{manifest['version']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
