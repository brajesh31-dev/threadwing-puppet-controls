# Run Ribbon

Encode real consecutive Unicode code-point runs into a compact list, then reverse a valid structured run list into the original string. The red thread spool follows actual run count.

## Contract

Source capped 64 Unicode code points. Runs are [single code point,count] pairs. Decoder accepts JSON array, positive counts and total <=64; invalid text retained as a draft without changing committed source. Lossless including spaces and emoji.

Initial value: `{"source": "AAABBBCCDAA"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-run-ribbon name="choice"><span slot="label">Run Ribbon</span></tw-run-ribbon>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
