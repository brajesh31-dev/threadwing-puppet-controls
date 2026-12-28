# Domino Jig

Seat actual two-cell pieces on a four-by-four board. Overlap and outside placements are rejected; the ivory tile slides to the current candidate and valid placed tiles keep their exact two cells.

## Contract

Board 4×4, value placements {cell:0–15,vertical:boolean} ordered; normalize drops colliding or out-of-bounds pieces. Set candidate by cell select and orientation. Place/remove last; complete means all 16 cells occupied. Candidate is local view state, not form value.

Initial value: `[]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-domino-jig name="choice"><span slot="label">Domino Jig</span></tw-domino-jig>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio J contracts](../../docs/folio-j/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
