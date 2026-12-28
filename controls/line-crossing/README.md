# Line Crossing

Set slopes and intercepts of two local lines; a brass crosshair physically tracks their exact intersection, or parks for parallel and coincident lines.

## Contract

Two lines y=m·x+b with integer m,b −3..3. Distinct slopes yield x=(b₂−b₁)/(m₁−m₂) and y=m₁·x+b₁. Equal slopes classify parallel or coincident. Plot covers x −6..6 and y −6..6; off-window points park with actual coordinates still visible.

Initial value: `{"m1": 1, "b1": 0, "m2": -1, "b2": 2}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-line-crossing name="choice"><span slot="label">Line Crossing</span></tw-line-crossing>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio Q contracts](../../docs/folio-q/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
