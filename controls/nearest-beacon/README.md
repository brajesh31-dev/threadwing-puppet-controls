# Nearest Beacon

Edit four paired points and a target, then select a distance metric. Real distances determine the nearest point, highlighted by a connecting line and a separately painted brass nib.

## Contract

Four local integer coordinate pairs 0–10, target same bound. Euclidean squared distance or Manhattan distance; exact ties select lower input index. Displays actual distances (Euclidean square-root, Manhattan integer). Not real-world navigation or measurement.

Initial value: `{"points": [[1, 8], [4, 2], [8, 3], [9, 9]], "target": [6, 6], "metric": "euclidean"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-nearest-beacon name="choice"><span slot="label">Nearest Beacon</span></tw-nearest-beacon>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
