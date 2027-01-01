# Component Guidelines

## Naming Conventions

- **Component ID**: `^[a-z0-9]+(?:-[a-z0-9]+)*$` (lowercase kebab-case, e.g. `plastic-chair`, `squat-toilet`).
- **Category**: One of `appliances`, `architecture`, `bathroom`, `characters`, `decor`, `electronics`, `furniture`, `kitchen`, `lighting`, `miscellaneous`, `vegetation`, `vehicles`. Subcategories (e.g. `furniture/chairs`) are supported in `registry/registry.json`.

## Technical Requirements

- **Self-Contained Procedural Geometry**: All geometry and procedural textures must be generated in TypeScript using `three` and optional helpers in `src/_shared/`.
- **Origin & Scale**: World units in meters; bottom of floor-standing objects aligned to `y = 0`.
- **Attribution & License**: Every submitted manifest must include `author.github_username` and `license` (`MIT` or `Apache-2.0`).
