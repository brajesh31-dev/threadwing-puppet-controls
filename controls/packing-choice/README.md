# Packing Choice

Choose eligible fictional props and capacity. The tray highlights the real highest-score subset under the weight constraint, with a brass tray marker following its selected count.

## Contract

Six fixed props A–F have (weight,score) [(3,5),(4,6),(5,9),(2,3),(6,11),(1,1)]. Eligibility mask 0–63, capacity 0–18. Enumerate subsets; choose max score, then lower weight, then lexical label sequence. Abstract fictional units, not currency.

Initial value: `{"capacity": 9, "mask": 63}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-packing-choice name="choice"><span slot="label">Packing Choice</span></tw-packing-choice>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio O contracts](../../docs/folio-o/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio O hosted browser and Pages gates at exact source commit `6d823984e7cae834910ab37741dadf1879fa7962`. Evidence: [Folio O testing](../../docs/folio-o/TESTING.md). No license grant is asserted.
