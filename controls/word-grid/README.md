# Word Grid

Enter a bounded local word and the actual four-by-four letter grid reveals every match in eight straight directions. The brass lens moves to the first matching start cell.

## Contract

Fixed rows CORD / MAPE / PINL / LEAF. Query uppercase A–Z only, max four characters. Every matching straight line in eight directions without wrapping is returned as ordered cell indices; one-character query counts each matching cell once. Empty query has no matches. No external lookup.

Initial value: `"CORD"`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-word-grid name="choice"><span slot="label">Word Grid</span></tw-word-grid>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
