# Folio K · native runtime contracts

Eight new independent, form-associated controls, all local and dependency-free. The eight Folio K controls are verified live, making 86 verified in total after the corrected hosted browser and Pages gates. Every effect is derived from canonical state and programmatic writes are silent.

## Bracket Nest

Enter a local symbolic bracket expression; an actual stack checks nesting and the brass clip seats at the first mismatch or end.

Up to 24 characters, only ()[]{} are retained. Returns first mismatch zero-based, expected closer or null, maximum nesting depth and validity. An unfinished opening sequence reports index equal to length. Empty is valid. The parser never evaluates code. Unbalanced or mismatched expressions set native custom validity; balanced restores it.

API and import: [component guide](../../controls/bracket-nest/README.md), [typed declaration](../../controls/bracket-nest/index.d.ts), [two-instance form demo](../../controls/bracket-nest/demo.html).

## Triangle Brace

Set three actual abstract side lengths. A triangle is constructed from their exact proportions only when the triangle inequality holds; a brass jaw tracks the apex.

Three integer sides 1–12. Valid only when every two sum to greater than the third. Heron area, perimeter and true geometric vertices are computed for valid sides. Impossible sides set native custom validity. The local illustration is educational, not structural or engineering advice.

API and import: [component guide](../../controls/triangle-brace/README.md), [typed declaration](../../controls/triangle-brace/index.d.ts), [two-instance form demo](../../controls/triangle-brace/demo.html).

## Stencil Fill

Toggle actual barriers and choose a seed on a four-by-four stencil. The paintbrush follows the seed and only reachable four-neighbor cells receive pigment.

Sixteen cells indexed row-first 0–15; mask encodes barriers, seed 0–15. Flood traversal excludes blocked and diagonal cells. The filled region is a sorted list derived from state. Native select and labeled barrier buttons.

API and import: [component guide](../../controls/stencil-fill/README.md), [typed declaration](../../controls/stencil-fill/index.d.ts), [two-instance form demo](../../controls/stencil-fill/demo.html).

## Pairing Shuttle

Permit or forbid actual pairings between three left and three right workshop labels. The shuttle traces a deterministic maximum one-to-one matching.

Nine edges in row-first left A/B/C to right X/Y/Z; bitmask 0–511. Exhaustive bounded search chooses the maximum cardinality and lexicographically smallest ordered pair list on ties. Matches are one-to-one; unused permitted edges are faint, chosen edges are solid.

API and import: [component guide](../../controls/pairing-shuttle/README.md), [typed declaration](../../controls/pairing-shuttle/index.d.ts), [two-instance form demo](../../controls/pairing-shuttle/demo.html).

## Prefix Ledger

Edit five signed amounts and select an inclusive range. The actual cumulative totals and exact range sum appear in the original paper ledger, with the slider moving over the end column.

Five signed integers -9 through 9; start/end zero-based 0–4, normalize orders them. Prefix includes initial zero; sum is prefix[end+1]-prefix[start]. Endpoint edits reconcile the opposite end if crossed.

API and import: [component guide](../../controls/prefix-ledger/README.md), [typed declaration](../../controls/prefix-ledger/index.d.ts), [two-instance form demo](../../controls/prefix-ledger/demo.html).

## Remainder Wheel

Choose coefficient, remainder and modulus. The dark wood wheel marks every exact local solution of a·x ≡ b mod m; the brass pointer turns toward the first solution.

Coefficient 0–24, remainder 0–24, modulus 2–12. Returns all x from 0 through m−1 satisfying (a*x)%m===b%m. The zero coefficient and impossible cases are handled. Educational arithmetic only, not authentication or cryptography.

API and import: [component guide](../../controls/remainder-wheel/README.md), [typed declaration](../../controls/remainder-wheel/index.d.ts), [two-instance form demo](../../controls/remainder-wheel/demo.html).

## Search Caliper

Choose a lookup value; the sliding brass loupe follows the final insertion boundary of a real binary search over a fixed sorted collection, with the probe trace visible.

Target integer 0–30. Fixed sorted set [2,5,5,9,14,18,24,24]. Standard half-open binary lower bound returns first index with item ≥ target or 8 if absent, with actual visited midpoints. Exact match is separate from insertion index.

API and import: [component guide](../../controls/search-caliper/README.md), [typed declaration](../../controls/search-caliper/index.d.ts), [two-instance form demo](../../controls/search-caliper/demo.html).

## Kernel Press

Edit nine actual small values and choose a fixed three-by-three coefficient stencil. The brass press tracks the signed weighted sum, and the signed weighted sum is computed locally.

Nine integers −3 through 3 in row-major order; kernel identity(center), cross (center plus four neighbors), horizontal edge (left−1/right+1), or sharpen (center5, orthogonal −1). Output is the exact dot product of nine values with weights, no external image processing.

API and import: [component guide](../../controls/kernel-press/README.md), [typed declaration](../../controls/kernel-press/index.d.ts), [two-instance form demo](../../controls/kernel-press/demo.html).

## Native lifecycle

The host owns its shadow root and ElementInternals. Connected listeners use AbortController and are removed on disconnect. Reconnect preserves state without duplicate listeners. Disabled hosts and disabled ancestor fieldsets omit entries from FormData. Default state is restored on reset. Values are copies and custom event snapshots are independent. Input/change events are emitted once per accepted meaningful edit: underlying shadow-native input/change propagation is stopped. Named label slot and parts support safe integration. Bracket Nest and Triangle Brace set custom native validity on real invalid domain state; other controls allow valid empty/no-result states.
