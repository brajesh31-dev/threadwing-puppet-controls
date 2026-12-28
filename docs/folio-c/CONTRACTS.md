# State and events

All eight components are form-associated and accept a disabled property/attribute. The value property is normalized, programmatic updates and native form reset are silent, and initial values are captured on first connection. Shadow native inputs commit actual user interactions to the public value. A successful distinct native action emits threadwing-change with value, previous, action. The event bubbles and is composed; arrays are copies, not references into private state. Equality prevents duplicate no-op events. Forms submit decimal strings for integer controls, JSON for the balance tuple, and plain strings for palette, tab and revision selection. Disabled controls omit the value.

| Element | Initial | Normalization | Native action |
|---|---|---|---|
| Cue timeline | 0 | round and clamp 0–4 | scrub/previous/next |
| Prop cabinet | tools | tools/cloth/papers whitelist | choose/keyboard |
| Proof checklist | 0 | completion prefix 0–3 | complete/reopen |
| Counterweight balance | [2,2] | pair of integers 0–6 | left/right/match |
| Folio index | 1 | round and clamp 1–7 | direct/first/prev/next/last |
| Enamel palette | #964f39 | four hex whitelist | swatch |
| Cloth comparator | 50 | integer 0–100 | reveal/zero/half/full |
| Revision tile | plain | three motifs | commit/undo/redo |

For balance, an invalid or omitted numeric field defaults to 2 (empty numeric string becomes zero), and each side is clamped separately. Matching equal counts does not mean a zero signed moment. For revision, a programmatic setter or value attribute reinitializes history; subsequent user commits only append a different motif. The maximum history is twenty including the current revision. Undo does not erase future until a new commit. Reset restores initial value without retaining later history. A disabled action is suppressed by the runtime and native controls.

All domain operations are synthetic local state. There is no actual certification, external storage, playback, network action, or file export.
