# Partition Tower

Select a small integer and a largest permitted part; the actual number of unordered positive partitions appears and a fabric carriage slides to that count.

## Contract

Integer n 0..12, largest permitted part 1..12. Count unordered multisets of positive integers summing to n with each part at most cap. Empty partition counts once for n=0. Dynamic program uses increasing part sizes; examples return first four descending partitions.

Initial value: `{"n": 5, "cap": 5}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-partition-tower name="choice"><span slot="label">Partition Tower</span></tw-partition-tower>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio Q contracts](../../docs/folio-q/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is a newly authored source candidate; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
