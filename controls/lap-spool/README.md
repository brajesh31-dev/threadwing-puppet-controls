# Lap Spool

Run a genuine local monotonic stopwatch, pause/resume, and record up to eight cumulative lap splits. The independent brass needle rotates with measured elapsed seconds.

## Contract

Elapsed milliseconds derived from performance.now, no wall-clock dependence. Starts with zero, pause snapshots, resume uses new monotonic epoch. Lap is an explicit cumulative snapshot; eight maximum. Reset stops. Form JSON local elapsedMs/laps/running. No scientific precision or actual timing claim.

Initial value: `{"elapsedMs": 0, "laps": [], "running": false}`. Set a different value with the native element's `value` property, not a string-interpolated shadow DOM. Form submission through ElementInternals serializes a JSON value under the element's name; disabled elements omit form entries. Reset restores the documented initial state without user change events. The `threadwing-change` event is bubbling and composed, exposes cloned previous/current data and an action string; native input/change bubbles too. Programmatic assignments do not emit events. The label slot is optional. The two native demo instances are isolated.

## Try the standalone source preview

```html
<script type="module" src="./index.js"></script>
<tw-lap-spool name="choice"><span slot="label">Lap Spool</span></tw-lap-spool>
```

[Local demo](demo.html) · [Type declaration](index.d.ts) · [Folio I contracts](../../docs/folio-i/CONTRACTS.md)

## Material and interaction

Original generated transparent wood/brass atlas crops are embedded in the standalone source. The decorative frame does not receive pointer events; actual state indicators sit in an explicit higher paint layer and use normal native inputs. Motion is a local visualization, not a physical measurement or service. Reduced motion reduces decorative transitions to near zero. Keyboard controls retain focus and each input has a visible label and live textual state.

No runtime dependencies, network calls, audio, real external service, private data, or registry availability. This is an independently reconstructed source candidate following lost local drafts; hosted tests and publication must be independently verified before calling it live. No license grant is asserted.
