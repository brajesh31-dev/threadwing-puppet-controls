# Flow Loom

Adjust capacities on a fictional five-node path network. Real augmenting paths compute the exact maximum local flow and the source-side cut; cords show actual used/capacity values.

## Contract

Directed acyclic graph SA, SB, AB, AC, BC, BT, CT with integer capacities 0–5. Edmonds-Karp residual breadth-first augmentations; returns maximum integral value, original edges’ used flow and residual reachable source-side cut. Pure educational graph model, no real network control.

Initial value: `[3, 2, 2, 2, 3, 2, 4]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-flow-loom name="choice"><span slot="label">Flow Loom</span></tw-flow-loom>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
