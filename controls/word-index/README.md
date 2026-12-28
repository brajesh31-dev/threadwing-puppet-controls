# Word Index

Type actual local text and see deterministic Unicode token frequencies, plus literal case-insensitive highlighting in a rendered slate panel. The brass bookmark follows matching coverage.

## Contract

Text capped 180 Unicode code points; tokens are runs of letters, combining marks and numeric code points with optional interior apostrophe; lower-case NFC normalized, frequency desc with first-occurrence ties. Query capped32 code points; literal exact substring of the original text under case folding, not regex. No external lookup.

Initial value: `{"text": "Thread cord thread brass. Élan élan.", "query": "thread"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-word-index name="choice"><span slot="label">Word Index</span></tw-word-index>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
