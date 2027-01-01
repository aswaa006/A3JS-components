#!/usr/bin/env python3
"""Validate registry/registry.json entries, entrypoints, dependencies, and imports."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = REPO_ROOT / "registry" / "registry.json"
IMPORT_RE = re.compile(r"""from\s+['"](\.[^'"]+)['"]""")
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


class RegistryValidationError(RuntimeError):
    """Raised when registry/registry.json or a component entrypoint is invalid."""


def validate_registry(registry_path: Path = DEFAULT_REGISTRY) -> list[str]:
    if not registry_path.exists():
        raise RegistryValidationError(f"Registry not found: {registry_path}")

    data = json.loads(registry_path.read_text(encoding="utf-8"))
    components = data.get("components")
    if not isinstance(components, list) or not components:
        raise RegistryValidationError("Registry 'components' must be a non-empty list.")

    seen_ids: set[str] = set()
    for comp in components:
        comp_id = comp.get("id")
        if not comp_id or not isinstance(comp_id, str) or not ID_RE.match(comp_id):
            raise RegistryValidationError(f"Invalid component id: {comp_id!r}")
        if comp_id in seen_ids:
            raise RegistryValidationError(f"Duplicate component id: {comp_id}")
        seen_ids.add(comp_id)

        version = comp.get("version", "")
        if not isinstance(version, str) or not SEMVER_RE.match(version):
            raise RegistryValidationError(f"Component '{comp_id}' has invalid semver version: {version!r}")

        for key in ("entrypoint", "factory"):
            rel = comp.get(key)
            if not rel:
                raise RegistryValidationError(f"Component '{comp_id}' missing '{key}'.")
            target = REPO_ROOT / rel
            if not target.exists():
                raise RegistryValidationError(f"Component '{comp_id}' {key} missing: {rel}")

        for dep in comp.get("dependencies", []):
            dep_path = REPO_ROOT / dep
            if not dep_path.exists():
                raise RegistryValidationError(f"Component '{comp_id}' dependency missing: {dep}")

        factory_path = REPO_ROOT / comp["factory"]
        factory_text = factory_path.read_text(encoding="utf-8")
        if "work/" in factory_text or "workspaces/" in factory_text:
            raise RegistryValidationError(f"Component '{comp_id}' contains workspace-specific path references.")

        for rel_import in IMPORT_RE.findall(factory_text):
            resolved = (factory_path.parent / rel_import).resolve()
            if not resolved.exists():
                raise RegistryValidationError(
                    f"Component '{comp_id}' has broken relative import '{rel_import}' in {comp['factory']}"
                )

    return sorted(seen_ids)


def main() -> int:
    ids = validate_registry()
    print(f"REGISTRY_OK: {len(ids)} components validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
