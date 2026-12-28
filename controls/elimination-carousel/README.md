# Elimination Carousel

Select a ring size and count step, then advance the circular rehearsal sequence. Actual counted-out labels disappear from the ring; the brass pointer identifies the next label and final remaining label.

## Contract

Ring size 3–8, step 1–8, turn 0–size−1. Josephus-style counting from index0; remove each step-th label, resume from following index. The order includes final remaining label as last entry. Next/previous traverse the deterministic prefix; changing size/step resets turn. Fictional labels only.

Initial value: `{"size": 6, "step": 3, "turn": 0}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-elimination-carousel name="choice"><span slot="label">Elimination Carousel</span></tw-elimination-carousel>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio M contracts](../../docs/folio-m/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio M hosted browser and Pages gates at exact source commit `b5b3c36acf0e65f6e6c92d1b99b1b0d2e44c53e9`. Evidence: [Folio M testing](../../docs/folio-m/TESTING.md). No license grant is asserted.
