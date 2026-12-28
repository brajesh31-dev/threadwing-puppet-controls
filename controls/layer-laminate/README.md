# Layer Laminate

Adjust two actual glaze opacities and their stacking order. The ivory paper panel displays a true source-over composite, with the separate glass clip marking the front layer.

## Contract

Fixed opaque base RGB (236,220,183), amber source (178,65,45), blue source (46,92,120), alpha integers 0–100. Source-over RGB channels computed in stacking order, rounded only at final output. No real pigment or optical measurement.

Initial value: `{"amber": 60, "blue": 45, "front": "amber"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-layer-laminate name="choice"><span slot="label">Layer Laminate</span></tw-layer-laminate>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio N contracts](../../docs/folio-n/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio N hosted browser and Pages gates at corrected source commit `b23c4e543d4b2aa9344c4356687ecec5e0149cc5`; the Folio N manual live visual review checkpoint subsequently confirmed Determinant Slate and Layer Laminate. Evidence: [Folio N testing](../../docs/folio-n/TESTING.md). No license grant is asserted.
