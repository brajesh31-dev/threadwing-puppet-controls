# Track Allocator

Set four actual rehearsal intervals. The green rail assigns each to the first available non-overlapping lane; the minimum number of lanes and true interval placement update.

## Contract

Four nonempty half-open integer ranges [start,end) inside 0–12; start 0–11, end 1–12. Normalization raises end to at least start+1. Sort by start then source order, reuse the first lane whose last end ≤ start, otherwise allocate a new lane. Touching endpoints share a lane.

Initial value: `[[0, 4], [2, 6], [4, 8], [8, 12]]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-track-allocator name="choice"><span slot="label">Track Allocator</span></tw-track-allocator>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio N contracts](../../docs/folio-n/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio N hosted browser and Pages gates at corrected source commit `b23c4e543d4b2aa9344c4356687ecec5e0149cc5`; the Folio N manual live visual review checkpoint subsequently confirmed Determinant Slate and Layer Laminate. Evidence: [Folio N testing](../../docs/folio-n/TESTING.md). No license grant is asserted.
