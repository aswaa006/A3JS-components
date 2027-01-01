## Component Submission

- **Component ID**:
- **Category / Subcategory**:
- **Version**:
- **Author (`@github_username`)**:
- **License**: `MIT` / `Apache-2.0`

### Checklist
- [ ] `component.manifest.json` passes `schemas/manifest.schema.json`
- [ ] `python3 scripts/validate_registry.py` passes
- [ ] `python3 -m unittest discover -s tests -v` passes
- [ ] `node tests/smoke_test_components.mjs` passes
- [ ] No external network/filesystem calls or workspace-specific paths
