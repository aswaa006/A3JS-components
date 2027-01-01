# Contributing to A3JS-components (`@a3js/components`)

Thank you for contributing reusable procedural Three.js components to the **A3JS** community library!

## Contribution Workflow

1. Create and validate your procedural component inside your own project workspace first.
2. Add a `component.manifest.json` conforming to `schemas/manifest.schema.json`.
3. Ensure your component:
   - Uses a unique kebab-case `id` (e.g., `wooden-study-desk`).
   - Exports `createComponent` (and a named factory function) from `index.ts` returning a `THREE.Group` or `THREE.Object3D`.
   - Has no external network calls, filesystem access, `eval`, or workspace-specific paths.
   - Only imports `three` and relative files within its folder or `src/_shared/`.
4. Open a Pull Request against `main` (automated PRs from `img2threejs-platform` also follow this path).
5. Maintainers review visual quality, geometry/material standards, and CI results before merging. Direct pushes to `main` and automatic merges are disabled.

## Semantic Versioning

- **PATCH (`1.0.x`)**: Geometry/material bug fixes that preserve bounding dimensions and factory signature.
- **MINOR (`1.x.0`)**: Backward-compatible optional parameters or new components.
- **MAJOR (`x.0.0`)**: Breaking changes to factory parameters, origin/pivot, or exported API.
