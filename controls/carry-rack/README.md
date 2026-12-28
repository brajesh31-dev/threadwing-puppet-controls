# Carry Rack

Edit two whole local counts. The paper rack shows the real decimal addition columns and outgoing carries, with a brass pointer moving to the highest carried column.

## Contract

Two whole integers 0–999; addition is exact. The columns are units, tens, hundreds and result-overflow thousands. Each column returns both input digits, incoming carry, result digit and outgoing carry. Educational integer arithmetic, not currency.

Initial value: `{"a": 178, "b": 256}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-carry-rack name="choice"><span slot="label">Carry Rack</span></tw-carry-rack>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio L contracts](../../docs/folio-l/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio L hosted browser and Pages gates at exact source commit `29641be33bea86e13b25e06180c0877a99b397e8`. Evidence: [Folio L testing](../../docs/folio-l/TESTING.md). No license grant is asserted.
