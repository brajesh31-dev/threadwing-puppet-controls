# Latin Folio

Fill a local four-by-four Latin pattern. The proof stamp follows the first conflicting row; duplicate symbols in any row or column are identified, and a complete conflict-free square is recognized.

## Contract

Sixteen row-first values 0–4, with zero empty. Conflicts are all nonzero cells sharing the same symbol in a row or column. Complete means no zeros and no conflicts. Duplicate conflicts set native custom validity; a partial conflict-free square is a valid draft.

Initial value: `[1, 2, 0, 0, 2, 1, 0, 0, 0, 0, 1, 2, 0, 0, 2, 1]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-latin-folio name="choice"><span slot="label">Latin Folio</span></tw-latin-folio>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio L contracts](../../docs/folio-l/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio L hosted browser and Pages gates at exact source commit `29641be33bea86e13b25e06180c0877a99b397e8`. Evidence: [Folio L testing](../../docs/folio-l/TESTING.md). No license grant is asserted.
