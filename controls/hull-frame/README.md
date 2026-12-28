# Hull Frame

Edit five paired local coordinates. The wood frame computes the actual convex hull of the unique points and its area; a separate brass nib follows the final hull vertex.

## Contract

Five integer coordinate pairs 0–10. Andrew monotone chain, sorted lexicographic unique points, discard collinear interior points. Hull is counterclockwise beginning at lexicographic minimum; degenerate cases return one point or segment with zero area. Educational geometry.

Initial value: `[[1, 1], [8, 2], [6, 8], [3, 5], [1, 7]]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-hull-frame name="choice"><span slot="label">Hull Frame</span></tw-hull-frame>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio O contracts](../../docs/folio-o/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio O hosted browser and Pages gates at exact source commit `6d823984e7cae834910ab37741dadf1879fa7962`. Evidence: [Folio O testing](../../docs/folio-o/TESTING.md). No license grant is asserted.
