# Priority Dispenser

Place original local prop tickets in a real stable priority queue. The carved rack presents highest-first order and its brass dispenser releases that exact ticket.

## Contract

At most six synthetic tickets with labels in a fixed local vocabulary, priorities 1–5 and immutable increasing IDs. An enqueue adds a ticket; highest priority is dequeued first, FIFO among equal priorities. Host assignment is normalized; form serializes queue and next ID. No external jobs.

Initial value: `{"queue": [{"id": 1, "label": "Mask", "priority": 3}, {"id": 2, "label": "Cord", "priority": 1}], "nextId": 3}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-priority-dispenser name="choice"><span slot="label">Priority Dispenser</span></tw-priority-dispenser>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
