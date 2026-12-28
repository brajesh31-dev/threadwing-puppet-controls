# Recency Rack

Choose a local cache capacity and touch fictional labels. The rack retains only the most recently touched labels, actually promotes reused entries, and evicts the least recent when full.

## Contract

Capacity 1–4; unique labels A–F ordered newest to oldest. Touch existing label moves it to front; touching fresh inserts at front and truncates tail to capacity. Capacity reduction drops oldest. No network, storage service or private data.

Initial value: `{"capacity": 3, "keys": ["C", "B", "A"]}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-recency-rack name="choice"><span slot="label">Recency Rack</span></tw-recency-rack>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
