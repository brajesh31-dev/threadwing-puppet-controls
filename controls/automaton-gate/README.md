# Automaton Gate

Enter a real sequence of A/B rehearsal cues. The puppet traverses the three-stage carved gate based on the deterministic automaton that recognizes the suffix ABA.

## Contract

Uppercase A/B only, maximum 24 accepted characters. Four states 0,1,2,3 track longest suffix matching prefix of ABA; state3 is accepting. Native textarea, buttons append, clear. Invalid characters are normalized away; no code evaluation.

Initial value: `"AB"`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-automaton-gate name="choice"><span slot="label">Automaton Gate</span></tw-automaton-gate>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio J contracts](../../docs/folio-j/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
