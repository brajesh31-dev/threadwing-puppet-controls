# Life Stencil

Edit a sixteen-cell stencil and advance one actual cellular generation. The separately painted dibber follows the first predicted birth (or first removal if no birth); each living cell is derived from the rule, not a visual preset.

## Contract

Four-by-four finite nonwrapping board, row-first mask 0–65535, generation 0–999. Moore neighborhood (eight neighbors): birth exactly three, survive two or three, otherwise empty. Step computes next mask and increments generation; editing or clearing resets generation.

Initial value: `{"mask": 112, "generation": 0}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-life-stencil name="choice"><span slot="label">Life Stencil</span></tw-life-stencil>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio M contracts](../../docs/folio-m/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio M hosted browser and Pages gates at exact source commit `b5b3c36acf0e65f6e6c92d1b99b1b0d2e44c53e9`. Evidence: [Folio M testing](../../docs/folio-m/TESTING.md). No license grant is asserted.
