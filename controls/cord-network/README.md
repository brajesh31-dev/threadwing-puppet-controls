# Cord Network

Toggle the six possible cords among four rehearsal pegs; real connected groups appear on the board and the brass shuttle follows the number of connected groups.

## Contract

Four fixed nodes A–D, six undirected edges in AB, AC, AD, BC, BD, CD order. Value is a six-bit mask (0–63), ordered connected components are computed by graph traversal. Buttons toggle individual edges by keyboard/touch; no network access.

Initial value: `21`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-cord-network name="choice"><span slot="label">Cord Network</span></tw-cord-network>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio J contracts](../../docs/folio-j/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.

## Material registration

The independently painted walnut board is exactly 354 × 243 pixels. The SVG native coordinate plane shares its centered contain-fit box. Cord endpoints are registered to the four actual brass grommet centers (64, 73), (288, 73), (64, 173), (288, 173), while small thread knots sit inside occupied holes and etched labels sit to the outer side. Empty holes remain visibly inactive. The shuttle travels below the lower pegs so it never obscures the graph. Browser verification compares the decoded artwork and actual endpoint/label hit geometry at each test viewport.
