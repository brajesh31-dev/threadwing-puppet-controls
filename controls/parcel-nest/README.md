# Parcel Nest

Choose actual wooden parcel sizes and pack them into fixed ten-unit crates. Each parcel appears in its real first-fit crate, opening a new crate only when necessary.

## Contract

At most eight integer parcel sizes 1–10, in insertion order. First-fit (not optimal) scans existing crates in order for sufficient remaining capacity. Add, remove last, clear; derived bins preserve insertion order.

Initial value: `[6, 4, 7, 2]`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-parcel-nest name="choice"><span slot="label">Parcel Nest</span></tw-parcel-nest>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio J contracts](../../docs/folio-j/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
