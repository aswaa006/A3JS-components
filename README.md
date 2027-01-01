# A3JS-components (`@a3js/components`)

Official community library of reusable, procedural Three.js components for the **A3JS** ecosystem (`https://github.com/aswaa006/A3JS-components`).

## Contents

- `src/` — 30+ validated procedural Three.js TypeScript component factories organized by category (`appliances`, `architecture`, `bathroom`, `characters`, `decor`, `electronics`, `furniture`, `kitchen`, `lighting`) plus `src/_shared/materials.ts`.
- `registry/registry.json` — Central component index consumed by **A3JS** (Mode A / Mode B) and **A3JS-platform**.
- `schemas/manifest.schema.json` — JSON Schema for `component.manifest.json` submissions.
- `scripts/` — Validation (`validate_registry.py`, `validate_component.py`) and deterministic search (`discover_components.py`).
- `tests/` — Registry, discovery, and Node.js TypeScript factory smoke tests.

## Quick Validation

```bash
python3 scripts/validate_registry.py
python3 -m unittest discover -s tests -v
node tests/smoke_test_components.mjs
```

## Discovery

```bash
python3 scripts/discover_components.py --query chair --category furniture
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/COMPONENT_GUIDELINES.md](docs/COMPONENT_GUIDELINES.md). All contributions require PR review and passing CI checks.
