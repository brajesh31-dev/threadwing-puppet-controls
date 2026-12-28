# Delimited Folio

Edit a bounded local record and select its separator. The actual parsed fields appear on paper, with a brass opener aligned to the first real separator.

## Contract

One local delimited record, maximum 40 Unicode code points; separator comma, semicolon or vertical bar. Unquoted fields may not contain quote; quoted fields use double quotes and doubled quote escapes, after closing quote only separator/end is valid. CR/LF invalid. Empty fields retained. Invalid record sets native custom validity.

Initial value: `{"source": "oak,\"red,blue\",pin", "delimiter": ","}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-delimited-folio name="choice"><span slot="label">Delimited Folio</span></tw-delimited-folio>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
