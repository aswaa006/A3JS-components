import { readFile } from 'node:fs/promises';
import { pathToFileURL } from 'node:url';
import path from 'node:path';
import assert from 'node:assert/strict';

if (typeof globalThis.document === 'undefined') {
  const noop = () => {};
  const gradStub = { addColorStop: noop };
  const ctxStub = new Proxy(
    {
      createImageData: (w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }),
      createRadialGradient: () => gradStub,
      createLinearGradient: () => gradStub,
    },
    { get: (target, prop) => (prop in target ? target[prop] : noop) },
  );
  globalThis.document = {
    createElement: (tag) =>
      tag === 'canvas'
        ? { width: 256, height: 256, getContext: () => ctxStub }
        : {},
  };
}

const repoRoot = path.resolve(import.meta.dirname, '..');
const registry = JSON.parse(await readFile(path.join(repoRoot, 'registry', 'registry.json'), 'utf8'));

let passed = 0;
for (const comp of registry.components) {
  const entryUrl = pathToFileURL(path.join(repoRoot, comp.entrypoint)).href;
  const mod = await import(entryUrl);
  assert.equal(typeof mod.createComponent, 'function', `${comp.id} must export createComponent()`);
  const obj = mod.createComponent();
  assert.ok(obj && (obj.isObject3D || obj.isTexture), `${comp.id} createComponent() must return a THREE.Object3D or THREE.Texture`);
  if (obj.isObject3D) {
    assert.ok(obj.children.length > 0, `${comp.id} must contain at least one child mesh/group`);
  }
  passed += 1;
}

console.log(`SMOKE_OK: ${passed}/${registry.components.length} component factories executed`);
