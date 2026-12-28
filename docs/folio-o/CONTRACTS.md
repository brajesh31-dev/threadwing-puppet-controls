# Folio O · native runtime contracts

Eight newly implemented native form-associated controls, independent and dependency-free. All eight Folio O controls passed hosted native browser and Pages gates, bringing the verified live total to 118. Independent live Hanoi Stand and Byte Rail review confirmed actual state and motion. Every visual effect derives from actual state; local point/label choices are illustrative.

## Hull Frame

Edit five paired local coordinates. The wood frame computes the actual convex hull of the unique points and its area; a separate brass nib follows the final hull vertex.

Five integer coordinate pairs 0–10. Andrew monotone chain, sorted lexicographic unique points, discard collinear interior points. Hull is counterclockwise beginning at lexicographic minimum; degenerate cases return one point or segment with zero area. Educational geometry.

Native API and local source: [component guide](../../controls/hull-frame/README.md), [typed declaration](../../controls/hull-frame/index.d.ts), [two-instance demo](../../controls/hull-frame/demo.html).

## Packing Choice

Choose eligible fictional props and capacity. The tray highlights the real highest-score subset under the weight constraint, with a brass tray marker following its selected count.

Six fixed props A–F have (weight,score) [(3,5),(4,6),(5,9),(2,3),(6,11),(1,1)]. Eligibility mask 0–63, capacity 0–18. Enumerate subsets; choose max score, then lower weight, then lexical label sequence. Abstract fictional units, not currency.

Native API and local source: [component guide](../../controls/packing-choice/README.md), [typed declaration](../../controls/packing-choice/index.d.ts), [two-instance demo](../../controls/packing-choice/demo.html).

## Probability Shuttle

Choose a fictional three-state transition pattern, initial state and finite step count. The loom shows mathematically conserved exact distribution fractions, and the red-thread shuttle moves toward the most occupied state.

States A,B,C. Scenarios steady [[8,1,1],[1,8,1],[1,1,8]], circulate [[2,8,0],[0,2,8],[8,0,2]], settle [[2,4,4],[0,5,5],[0,0,10]], rows sum to ten. Initial mass is one state, 0–8 steps, exact integer numerator vector over denominator 10^steps. Leader ties A,B,C. Educational probability, no prediction or real risk.

Native API and local source: [component guide](../../controls/probability-shuttle/README.md), [typed declaration](../../controls/probability-shuttle/index.d.ts), [two-instance demo](../../controls/probability-shuttle/demo.html).

## Hanoi Stand

Choose an origin and destination peg and move the top disc. Four actual wood-and-brass discs occupy their true stack positions; only a smaller disc may sit on a larger one.

Three peg arrays in bottom-to-top order, exactly unique discs 1–4, descending each stack. Invalid host assignment resets to [[4,3,2,1],[],[]]. Source and destination are local draft choices; a legal move moves one top disc to an empty peg or larger top. Complete when all discs occupy peg C. Reset restores initial state.

Native API and local source: [component guide](../../controls/hanoi-stand/README.md), [typed declaration](../../controls/hanoi-stand/index.d.ts), [two-instance demo](../../controls/hanoi-stand/demo.html).

## Nonogram Strip

Choose a fictional row clue and toggle its eight actual squares. The strip evaluates contiguous filled runs; the engraving punch follows the first mismatched run.

Eight-bit mask 0–255; fixed clue patterns 2,1 / 3 / 1,1,1 / 4,2. Computed runs are contiguous lengths of set bits from left to right. Exact matching required for native form validity. A mismatch identifies its first run, or a missing run if none remains.

Native API and local source: [component guide](../../controls/nonogram-strip/README.md), [typed declaration](../../controls/nonogram-strip/index.d.ts), [two-instance demo](../../controls/nonogram-strip/demo.html).

## Product Slate

Edit two actual two-by-two integer matrices. The slate shows their exact product and the separate brass nib highlights the output cell with largest absolute value.

Two row-major four-entry arrays a,b, integers −3..3. Product is ordinary A×B, each cell an actual row-column dot product. Largest absolute magnitude chooses first row-major cell on tie. Educational local arithmetic.

Native API and local source: [component guide](../../controls/product-slate/README.md), [typed declaration](../../controls/product-slate/index.d.ts), [two-instance demo](../../controls/product-slate/demo.html).

## Key Rack

Assign single letters to four fictional local actions and try one key in the dedicated focused field. Real duplicate assignments are identified, and an ivory key marker follows the uniquely matched action.

Four keys A–Z or empty for Next, Previous, Inspect, Reset labels. Duplicate nonempty keys invalidate form; empty unused keys are valid. Typing a letter or choosing it in the dedicated local try selector previews a unique mapping, ambiguous duplicate or unassigned, without triggering any global shortcut or real operation. No modifier shortcuts or external listeners.

Native API and local source: [component guide](../../controls/key-rack/README.md), [typed declaration](../../controls/key-rack/index.d.ts), [two-instance demo](../../controls/key-rack/demo.html).

## Byte Rail

Edit one canonical sixteen-bit whole number or either displayed byte. Switching byte order changes only the actual byte layout, and the separate brass slider follows the selected order.

Canonical unsigned integer 0–65535 and order big/little. Big displays high byte then low; little displays low then high. Byte edits 0–255 update the canonical number based on displayed significance. No network or security operation.

Native API and local source: [component guide](../../controls/byte-rail/README.md), [typed declaration](../../controls/byte-rail/index.d.ts), [two-instance demo](../../controls/byte-rail/demo.html).

## Native lifecycle

Each host owns its shadow root and ElementInternals. Connected native listeners use AbortController, are removed on disconnect and bind once when reconnected. Accepted state edits emit one native input/change pair and a bubbling composed custom event carrying independent snapshots. Programmatic writes and form reset are silent. Disabled host or fieldset removes its JSON form value. Native custom validity represents mismatched Nonogram runs or duplicate local key assignments; legal Hanoi drafts are local separately from canonical stack state. Key Rack preview emits only a separate threadwing-preview event while focusing the dedicated local selector; no global keyboard registration or actual application command is executed.
