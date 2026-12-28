# Quadratic Press

Edit three local polynomial coefficients. The slate draws the actual curve and real roots where they enter its window; a brass point follows the first real root or parks when no root lies in view.

## Contract

Integer coefficients a,b,c −3..3. If a≠0 use discriminant b²−4ac and real roots sorted ascending; a=0 gives linear/constant cases. Null roots means all real numbers, [] means none. Plot x −3 through 3, y dynamically fitted symmetric scale, descriptive educational math.

Initial value: `{"a": 1, "b": 0, "c": -1}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-quadratic-press name="choice"><span slot="label">Quadratic Press</span></tw-quadratic-press>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio P contracts](../../docs/folio-p/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
