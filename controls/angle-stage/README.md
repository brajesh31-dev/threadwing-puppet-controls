# Angle Stage

Set an actual local integer angle from zero through 359 degrees with a circular direct pointer or native keyboard range. A separately painted brass hand rotates to the selected angle.

## Contract

Canonical angle integer 0–359. Circular hit surface converts actual pointer coordinates top=0, clockwise increasing, normalized to 0..359; center press does not change. Pointer capture supports drag; native range provides keyboard and touch alternative. No navigational guidance.

Initial value: `{"angle": 45}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-angle-stage name="choice"><span slot="label">Angle Stage</span></tw-angle-stage>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
