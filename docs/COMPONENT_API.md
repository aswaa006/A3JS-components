# Component API Contract

Every component under `src/<category>/[<subcategory>/]<id>/` must provide:

1. `factory.ts`: Procedural Three.js builder returning a `THREE.Group` (or `THREE.Object3D`).
2. `index.ts`: Re-exports the named factory and `createComponent` alias:
   ```ts
   export { createExampleModel, createExampleModel as createComponent } from './factory.ts';
   ```
3. `README.md`: Concise description of proportions, materials, and optional parameters.
4. `registry/registry.json` entry with `id`, `name`, `category`, `description`, `entrypoint`, `factory`, `dependencies`, `features`, `version`, and `license`.
