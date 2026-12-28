# Half Float Rail

Edit the actual sixteen-bit half-precision word or its sign, exponent and fraction fields. The paper rail highlights the three bit groups and reports the exact decoded classification and finite value.

## Contract

Unsigned word 0–65535; bit15 sign, bits10–14 exponent, bits0–9 fraction. IEEE-754 binary16: exp0 fraction0 signed zero; exp0 nonzero subnormal ±fraction·2^−24; exp31 infinity/NaN classification; otherwise ±(1+fraction/1024)·2^(exp−15). Nonfinite cases use null numeric value. Educational local representation.

Initial value: `15360`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-half-float-rail name="choice"><span slot="label">Half Float Rail</span></tw-half-float-rail>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
