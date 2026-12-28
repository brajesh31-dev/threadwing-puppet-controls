# Horner Rack

Evaluate a bounded cubic with its real Horner intermediate accumulators; a brass nib tracks the final accumulator on a signed scale.

## Contract

Four integer coefficients, descending powers, −2..2; integer x −3..3. Intermediate accumulator starts at leading coefficient then multiplies by x and adds the next coefficient. Result equals actual cubic evaluation; bounds −80..80. Educational local arithmetic.

Initial value: `{"coefficients": [1, -2, 1, 0], "x": 2}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-horner-rack name="choice"><span slot="label">Horner Rack</span></tw-horner-rack>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio Q contracts](../../docs/folio-q/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
