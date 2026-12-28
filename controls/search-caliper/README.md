# Search Caliper

Choose a lookup value; the sliding brass loupe follows the final insertion boundary of a real binary search over a fixed sorted collection, with the probe trace visible.

## Contract

Target integer 0–30. Fixed sorted set [2,5,5,9,14,18,24,24]. Standard half-open binary lower bound returns first index with item ≥ target or 8 if absent, with actual visited midpoints. Exact match is separate from insertion index.

Initial value: `12`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-search-caliper name="choice"><span slot="label">Search Caliper</span></tw-search-caliper>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio K contracts](../../docs/folio-k/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio K hosted browser and Pages gates at corrected source commit `4a4bf439f9bc4e940f5845d8033500bfc2de3d36`. Evidence: [Folio K testing](../../docs/folio-k/TESTING.md). No license grant is asserted.
