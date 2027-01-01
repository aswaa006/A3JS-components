#!/usr/bin/env python3
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from discover_components import discover_components  # noqa: E402
from validate_component import ComponentValidationError, validate_manifest  # noqa: E402
from validate_registry import validate_registry  # noqa: E402


class TestComponentLibrary(unittest.TestCase):
    def test_all_30_components_validate(self) -> None:
        ids = validate_registry()
        self.assertEqual(len(ids), 30)
        self.assertIn("plastic-chair", ids)
        self.assertIn("squat-toilet", ids)
        self.assertIn("human-character-rigged", ids)

    def test_discovery_search(self) -> None:
        chairs = discover_components(query="chair", category="furniture")
        self.assertEqual([c["id"] for c in chairs], ["plastic-chair"])

    def test_manifest_validation_rejects_forbidden_apis(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            comp_dir = Path(tmp) / "bad-chair"
            comp_dir.mkdir()
            (comp_dir / "index.ts").write_text("export function createComponent() { eval('1'); }", encoding="utf-8")
            manifest = {
                "kind": "img2threejs.component-manifest",
                "id": "bad-chair",
                "name": "Bad Chair",
                "category": "furniture",
                "description": "A test component with forbidden eval.",
                "entrypoint": "index.ts",
                "factory": "createComponent",
                "version": "1.0.0",
                "author": {"github_username": "tester"},
                "license": "MIT",
            }
            manifest_path = comp_dir / "component.manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(ComponentValidationError):
                validate_manifest(manifest_path)


if __name__ == "__main__":
    unittest.main()
