# Huffman Tree

Set four local symbolic frequencies. The thread tree shows a deterministic minimum-weight merge; each actual prefix-free binary code and weighted code length updates.

## Contract

Frequencies A–D from 0–9; zero excludes a symbol. Repeatedly merge lowest weights, ties by sorted lexical leaf keys; left edge 0 and right 1. Single symbol uses code 0; zero symbols yield empty codes and zero cost. Local educational prefix coding; no remote data.

Initial value: `{"freq": [5, 2, 1, 1]}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-huffman-tree name="choice"><span slot="label">Huffman Tree</span></tw-huffman-tree>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio L contracts](../../docs/folio-l/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This original source preview passed the Folio L hosted browser and Pages gates at exact source commit `29641be33bea86e13b25e06180c0877a99b397e8`. Evidence: [Folio L testing](../../docs/folio-l/TESTING.md). No license grant is asserted.
