# Gear Coupler

Set both tooth counts and handwheel position; a separate pair of brass gear images rotates in opposing directions and the actual ideal gear ratio and driven phase update.

## Contract

Driver and driven tooth counts 12–60; driver angle 0–359 degrees. Ideal external gear ratio driver/driven; driven angle is negative driver angle times ratio modulo 360. Educational phase model, not mechanical clearance or physical gear design.

Initial value: `{"driver": 24, "driven": 36, "angle": 90}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-gear-coupler name="choice"><span slot="label">Gear Coupler</span></tw-gear-coupler>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio J contracts](../../docs/folio-j/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
