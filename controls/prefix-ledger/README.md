# Prefix Ledger

Edit five signed amounts and select an inclusive range. The actual cumulative totals and exact range sum appear in the original paper ledger, with the slider moving over the end column.

## Contract

Five signed integers -9 through 9; start/end zero-based 0–4, normalize orders them. Prefix includes initial zero; sum is prefix[end+1]-prefix[start]. Endpoint edits reconcile the opposite end if crossed.

Initial value: `{"values": [3, -2, 4, 1, -1], "start": 1, "end": 3}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-prefix-ledger name="choice"><span slot="label">Prefix Ledger</span></tw-prefix-ledger>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio K contracts](../../docs/folio-k/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio K hosted browser and Pages gates at corrected source commit `4a4bf439f9bc4e940f5845d8033500bfc2de3d36`. Evidence: [Folio K testing](../../docs/folio-k/TESTING.md). No license grant is asserted.
