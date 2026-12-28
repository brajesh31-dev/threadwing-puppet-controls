# Hanoi Stand

Choose an origin and destination peg and move the top disc. Four actual wood-and-brass discs occupy their true stack positions; only a smaller disc may sit on a larger one.

## Contract

Three peg arrays in bottom-to-top order, exactly unique discs 1–4, descending each stack. Invalid host assignment resets to [[4,3,2,1],[],[]]. Source and destination are local draft choices; a legal move moves one top disc to an empty peg or larger top. Complete when all discs occupy peg C. Reset restores initial state.

Initial value: `[[4, 3, 2, 1], [], []]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-hanoi-stand name="choice"><span slot="label">Hanoi Stand</span></tw-hanoi-stand>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio O contracts](../../docs/folio-o/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio O hosted browser and Pages gates at exact source commit `6d823984e7cae834910ab37741dadf1879fa7962`. Evidence: [Folio O testing](../../docs/folio-o/TESTING.md). No license grant is asserted.
