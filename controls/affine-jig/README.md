# Affine Jig

Adjust two signed scales, shear and translation of an abstract unit square. The real transformed parallelogram and signed area are plotted, including collapsed and reflected shapes.

## Contract

Scale X/Y, shear and translation X/Y each integer −2 to 2. For the fixed unit square vertices (0,0),(1,0),(1,1),(0,1), map (x,y) to (sx*x+shear*y+tx,sy*y+ty). Signed area equals sx*sy; zero is valid collapsed state, negative is reflection.

Initial value: `{"sx": 1, "sy": 1, "shear": 1, "tx": 0, "ty": 0}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-affine-jig name="choice"><span slot="label">Affine Jig</span></tw-affine-jig>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio L contracts](../../docs/folio-l/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio L hosted browser and Pages gates at exact source commit `29641be33bea86e13b25e06180c0877a99b397e8`. Evidence: [Folio L testing](../../docs/folio-l/TESTING.md). No license grant is asserted.
