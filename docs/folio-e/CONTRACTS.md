# Exact local contracts

All eight use a native custom element with a scoped shadow tree, form association, normalized value property and disabled property. User-caused distinct state changes emit threadwing-change, composed and bubbling, with cloned value and previous plus action. Programmatic setters and form resets are silent. A disabled control omits the corresponding form value and suppresses native action handling.

| Control | Initial value | Local shape and guard |
|---|---|---|
| Calendar Leaf | 2028-02-28 | ISO valid date 2028 only, string |
| Call Clock | 09:30 | HH:mm 00:00–23:59, cyclic, string |
| Stage Coordinate | [50,50] | independent integer x/y0–100, JSON array |
| Bundle Check | [] | fixed six member set, JSON array |
| Pigment Blend | [0,0] | 2 independent integer amounts0–10, JSON array |
| Line Compositor | Quiet stage paper proof / width20 | bounded string180 UTF-16, width8–32, JSON object |
| Literal Proof | paper cue paper / paper / cloth | bounded text/find/replace, JSON object |
| Outline Rack | expanded wood, empty selected | independent expanded groups + whitelisted full path, JSON object |

Date arithmetic uses UTC midnight deliberately to avoid DST/timezone drift, and invalid ISO dates restore the documented fallback. It does not read a system calendar or use real appointments. Clock increments by five minutes with wrap; native time field chooses any minute, and the hour angle includes minute contribution. No real time, alarm or countdown.

Stage Coordinate normalizes each axis independently and accepts actual primary pointer capture or native slider changes. Pointer cancellation ends capture; previously committed point remains selected. Native sliders give the same documented state. This is an abstract stage board, not real geography, navigation or targeting.

Bundle parent indeterminate is native input state derived from each group count. Group activation selects all when mixed or empty and clears all when fully selected. Child changes only one member. Color blending has fixed cream base weight2 and each RGB output channel is rounded after weighted average; the readonly color property returns a hex string. It is not actual paint mixing.

Line Compositor returns a fresh lines array. Explicit newlines split paragraphs; interword whitespace normalizes to one space, and words longer than width split on Unicode code points. This is not full grapheme segmentation or browser font shaping. Literal Proof uses only exact case-sensitive nonoverlapping string matches; output is bounded180 UTF-16 units after replacement. Empty find leaves text unchanged; a no-op preview cannot be committed. Both use literal textContent, not injected HTML.

Outline Rack maintains group expansion separately from leaf path. Collapsing a group retains its selected path, hidden descendants are not shown, and if programmatic collapse would hide focused child a group button receives focus. This is nested disclosure/list navigation, not an ARIA tree implementation or a security boundary.
