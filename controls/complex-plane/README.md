# Complex Plane

Set two abstract complex numbers. Their true product is plotted as an actual vector on the wooden plane; the separate brass compass pointer turns toward its computed direction.

## Contract

Four integers a,b,c,d in −3..3 for z=a+bi, w=c+di. Product (ac−bd, ad+bc), modulus hypot, argument atan2 in degrees; null argument at zero. Uniform coordinate scale and descriptive arithmetic only.

Initial value: `{"a": 2, "b": 1, "c": 1, "d": 2}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-complex-plane name="choice"><span slot="label">Complex Plane</span></tw-complex-plane>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio N contracts](../../docs/folio-n/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio N hosted browser and Pages gates at corrected source commit `b23c4e543d4b2aa9344c4356687ecec5e0149cc5`; the Folio N manual live visual review checkpoint subsequently confirmed Determinant Slate and Layer Laminate. Evidence: [Folio N testing](../../docs/folio-n/TESTING.md). No license grant is asserted.
