# Dot Cell

Choose a basic uncontracted English Braille letter or edit six actual dot positions. The embossed paper cell shows the real Unicode pattern and its matching basic letter, with the separate punch following the highest active dot.

## Contract

Mask 0–63; dot numbers 1–3 left column top-down and 4–6 right column top-down. Basic English A–Z uncontracted letter patterns only. Unknown/multimarker patterns remain custom; no translation or accessibility-device claim.

Initial value: `1`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-dot-cell name="choice"><span slot="label">Dot Cell</span></tw-dot-cell>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio N contracts](../../docs/folio-n/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio N hosted browser and Pages gates at corrected source commit `b23c4e543d4b2aa9344c4356687ecec5e0149cc5`; the Folio N manual live visual review checkpoint subsequently confirmed Determinant Slate and Layer Laminate. Evidence: [Folio N testing](../../docs/folio-n/TESTING.md). No license grant is asserted.
