# Local native state and model contracts

Each control has a single unique custom tag, normalized public value, disabled state and form association. Distinct user actions emit composed bubbling threadwing-change with value, previous (cloned) and action. Programmatic assignments and native form reset are silent. Initial state is captured at first connection; disabled form value is omitted.

| Control | Initial state | Guard and form |
|---|---|---|
| Hysteresis Gate | signal50, low30, high70, closed | separated bounds, memory preserved; JSON object |
| Response Cam | input50, linear | continuous readonly derived output; JSON object |
| Sample Bins | [1,4,4,7] | up to12 integer samples0–9, duplicates allowed; JSON array |
| Path Puzzle | [A1] | valid self-avoiding orthogonal path; JSON array |
| Logic Lantern | [false,false,false], AND | strict Boolean bits + operator; JSON object |
| Overlap Rail | A15–60, B40–80 | independently bounded intervals, overlap; JSON object |
| Set Loom | A amber/moon, B moon/star, union | independent whitelisted sets + operation; JSON object |
| Sort Shelf | source, ascending | fixed data stable sort key/direction; JSON object |

Hysteresis bounds: low integer0–99, high integer low+1..100, signal0–100. Signal at or above high opens, at or below low closes, otherwise retains supplied previous open. Native edits merge prior state, and an externally set object can explicitly provide open memory within band. The actual UI is synthetic, not a machinery control.

Response Cam derives 100×f(t) from t=input/100; f(t) is t, t² or √t. Exact computed number is readonly; rendered status rounds to one decimal. Sample Bins keeps order, repeated numeric samples, bounded maximum12, and readonly five-bin counts and arithmetic mean. Empty mean is null. Draft sample number is not form value, and native form reset restores draft4. Appending an empty numeric draft normalizes to zero; data is synthetic.

Path Puzzle accepts only A1-started orthogonally neighboring, distinct valid positions; invalid path suffix truncates at the first illegal step. Unvisited adjacent cells enabled, Back removes last, Reset A1. This is not navigation or a physical route. Logic inputs are strict booleans; AND all true, OR any true, XOR odd count. Operator selection recalculates, not changed by derived result.

Overlap intervals independently normalize integer0–100; host assignment sorts endpoints, native edit clamps to its peer. Intersection length is max(0,min(endA,endB)-max(startA,startB)), endpoint touching yields zero. Set Loom inputs use canonical allowed amber/leaf/moon/star, duplicates removed; union either, intersection both, difference A minus B. Derived order always canonical, fresh arrays. Sort Shelf fixed records moon2,bird1,leaf2,star3: source index, label or weight ascending/descending, source index breaks ties even descending. Actual DOM order derives from the selected comparator; no external records.
