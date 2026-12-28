# Bracket Nest

Enter a local symbolic bracket expression; an actual stack checks nesting and the brass clip seats at the first mismatch or end.

## Contract

Up to 24 characters, only ()[]{} are retained. Returns first mismatch zero-based, expected closer or null, maximum nesting depth and validity. An unfinished opening sequence reports index equal to length. Empty is valid. The parser never evaluates code. Unbalanced or mismatched expressions set native custom validity; balanced restores it.

Initial value: `"([{}])"`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-bracket-nest name="choice"><span slot="label">Bracket Nest</span></tw-bracket-nest>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio K contracts](../../docs/folio-k/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio K hosted browser and Pages gates at corrected source commit `4a4bf439f9bc4e940f5845d8033500bfc2de3d36`. Evidence: [Folio K testing](../../docs/folio-k/TESTING.md). No license grant is asserted.
