# Traversal Stand

Enable or disable actual child links in a seven-node local binary tree and choose a traversal. The real visit order updates, with the shuttle following the final visited node on the lower rail.

## Contract

Root A; fixed edges AB, AC, BD, BE, CF, CG in that bit order. Descendant nodes are included only when their parent remains reachable from root. Preorder, inorder, postorder and level order traverse enabled children with left before right. No real external filesystem or hierarchy.

Initial value: `{"mask": 63, "mode": "preorder"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-traversal-stand name="choice"><span slot="label">Traversal Stand</span></tw-traversal-stand>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
