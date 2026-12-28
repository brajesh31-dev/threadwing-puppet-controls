# Probability Shuttle

Choose a fictional three-state transition pattern, initial state and finite step count. The loom shows mathematically conserved exact distribution fractions, and the red-thread shuttle moves toward the most occupied state.

## Contract

States A,B,C. Scenarios steady [[8,1,1],[1,8,1],[1,1,8]], circulate [[2,8,0],[0,2,8],[8,0,2]], settle [[2,4,4],[0,5,5],[0,0,10]], rows sum to ten. Initial mass is one state, 0–8 steps, exact integer numerator vector over denominator 10^steps. Leader ties A,B,C. Educational probability, no prediction or real risk.

Initial value: `{"scenario": "circulate", "start": "A", "steps": 1}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-probability-shuttle name="choice"><span slot="label">Probability Shuttle</span></tw-probability-shuttle>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio O contracts](../../docs/folio-o/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio O hosted browser and Pages gates at exact source commit `6d823984e7cae834910ab37741dadf1879fa7962`. Evidence: [Folio O testing](../../docs/folio-o/TESTING.md). No license grant is asserted.
