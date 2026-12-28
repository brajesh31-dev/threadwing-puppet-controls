# Mirror Stencil

Edit a sixteen-cell pattern and choose its reflection axis. Actual mismatched pairs glow on the slate; mirror repair copies the canonical half of the board to its reflected counterpart.

## Contract

Mask 0–65535, row-first four-by-four; axis vertical left/right, horizontal top/bottom or main diagonal. Each unordered reflected pair is counted once; cells on the diagonal are invariant. Repair copies the lower-index cell to its partner, then symmetry is exact.

Initial value: `{"mask": 33, "axis": "vertical"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-mirror-stencil name="choice"><span slot="label">Mirror Stencil</span></tw-mirror-stencil>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio L contracts](../../docs/folio-l/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio L hosted browser and Pages gates at exact source commit `29641be33bea86e13b25e06180c0877a99b397e8`. Evidence: [Folio L testing](../../docs/folio-l/TESTING.md). No license grant is asserted.
