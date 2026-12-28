# State contracts

Each component emits threadwing-change only on a changed native user action. Detail is value, previous and action; bubbling and composed. Object/array values are cloned. Programmatic setter/attribute changes and form reset are silent; the first connected value is the reset default. The common disabled state omits the form value, prevents user edits and sets native disabled controls.

| Control | Initial state | Guard and form representation |
|---|---|---|
| Pegboard Layout | [] | A1–C3, unique sorted max4, JSON array |
| Shortcut Key | empty string | ordered optional Ctrl/Alt/Shift then A–Z or 0–9, string |
| Unit Gauge | {mm:25,unit:mm} | canonical mm 0–100 nearest 0.1, JSON object |
| Label Proof | empty invalid | capped12 UTF-16 units, raw string + native validity |
| Workshop Sort | {group:wood,item:peg} | exact whitelisted dependent pair, JSON object |
| Hanging Priority | props,cloth,paper,light | complete permutation, missing fixed items appended, JSON array |
| Branch Gate | phase0, empty branch, reviewed false | guarded phases0–2, JSON object |
| Craft Rubric | [0,0,0] | independent integer criteria0–3, JSON tuple |

Label Proof exposes a readonly valid property. Its empty or malformed value sets ElementInternals customError, and disabled clears that error. Constructing FormData does not validate a form; checkValidity/reportValidity or normal user submission does. Do not use a label proof as authentication, identity or an actual accepted credential. Raw text is literal and bounded.

Shortcut Key captures only on the explicit focused record button. Escape and blur cancel, no event for cancelled capture. Meta and unsupported keys are ignored. Touch can choose sample or clear; arbitrary key capture requires a keyboard. No command is registered or invoked. Use neutral synthetic labels such as Shift+A when testing; browser-reserved shortcuts may not reach the page.

Independent canonical gauge mm remains unchanged on a unit switch; the displayed cm number is mm/10. Native number editing normalizes on change. Empty amount converts to zero. Native number input's own constraints are not the host form value's constraint validation, which is unique to Label Proof here.

Branch Gate only permits progress to phase1 once branch is chosen and phase2 if explicitly reviewed. Back resets guard; normalized externally supplied impossible phase2 with no review becomes phase1, no branch becomes phase0. This is a local synthetic sequence, not an approval workflow. A decorative toy state does not confer authority to act outside the UI.
