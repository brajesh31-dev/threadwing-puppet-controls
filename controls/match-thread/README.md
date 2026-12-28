# Match Thread

Edit two short local sequences and compute a deterministic longest common subsequence. Actual matching links stretch between the corresponding peg positions in the loom.

## Contract

Each sequence limited 16 Unicode code points. Exact code-point case-sensitive LCS dynamic programming. For ties, skip a left-string character first; result pairs preserve ascending indices. Form stores both strings only. No fuzzy inference/real-world matching.

Initial value: `{"left": "ABCADE", "right": "BACDE"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-match-thread name="choice"><span slot="label">Match Thread</span></tw-match-thread>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
