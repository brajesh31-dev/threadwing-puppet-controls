# Route Stage

Set local connection costs between five prop labels and select endpoints. The brass carriage moves along the route-length rail as the actual cheapest route is highlighted; separate cords register to the real graph nodes.

## Contract

Five labels A–E; seven undirected links AB, AC, BD, CD, BC, CE, DE; cost 0 disables edge, 1–9 enables weight. Dijkstra chooses minimum cost and lexical path on equal totals. Source=destination costs zero, disconnected returns null. Not real navigation.

Initial value: `{"weights": [2, 4, 3, 2, 1, 6, 1], "from": "A", "to": "E"}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-route-stage name="choice"><span slot="label">Route Stage</span></tw-route-stage>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio M contracts](../../docs/folio-m/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio M hosted browser and Pages gates at exact source commit `b5b3c36acf0e65f6e6c92d1b99b1b0d2e44c53e9`. Evidence: [Folio M testing](../../docs/folio-m/TESTING.md). No license grant is asserted.
