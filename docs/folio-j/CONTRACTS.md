# Folio J · native runtime contracts

Eight independent controls, all native form-associated. The published count remains 70 until hosting is verified. Every effect is derived from canonical state; programmatic writes are silent.

## Cord Network

Toggle the six possible cords among four rehearsal pegs; real connected groups appear on the board and the brass shuttle follows the number of connected groups.

Four fixed nodes A–D, six undirected edges in AB, AC, AD, BC, BD, CD order. Value is a six-bit mask (0–63), ordered connected components are computed by graph traversal. Buttons toggle individual edges by keyboard/touch; no network access.

API and import: [component guide](../../controls/cord-network/README.md), [typed declaration](../../controls/cord-network/index.d.ts), [two-instance form demo](../../controls/cord-network/demo.html).

## Coin Counter

Set a fictional token amount and choose available denominations. The brass stack and numbered coin wells show the actual fewest-token exact solution, or no exact change.

Amount 0–40, enabled denominations 1, 3, 7, 10; dynamic programming chooses minimum count and prefers larger denominations on ties. This is local educational arithmetic, not currency or a payment. Empty denominations allow only zero.

API and import: [component guide](../../controls/coin-counter/README.md), [typed declaration](../../controls/coin-counter/index.d.ts), [two-instance form demo](../../controls/coin-counter/demo.html).

## Weekly Leaf

Select a local start weekday and recurring weekdays. Six actual next rehearsal offsets appear on the seven-slot calendar and the enamel marker moves to the first selected offset.

Start Monday=0 through Sunday=6, weekday bitmask Monday bit0. The next six occurrences include offset zero if selected; offsets from the fictional start, no external calendars or timezone. Empty selection yields no occurrences.

API and import: [component guide](../../controls/weekly-leaf/README.md), [typed declaration](../../controls/weekly-leaf/index.d.ts), [two-instance form demo](../../controls/weekly-leaf/demo.html).

## Permutation Rack

Choose an exact rank from 0–23 or increment it; the four physical ticket positions show the corresponding permutation, reconstructed without storing all possible orders.

Four unique labels A–D; 0–23 lexicographic factorial-number-system rank. Native number and next/previous buttons share canonical rank. The read-only order is independently generated from rank.

API and import: [component guide](../../controls/permutation-rack/README.md), [typed declaration](../../controls/permutation-rack/index.d.ts), [two-instance form demo](../../controls/permutation-rack/demo.html).

## Domino Jig

Seat actual two-cell pieces on a four-by-four board. Overlap and outside placements are rejected; the ivory tile slides to the current candidate and valid placed tiles keep their exact two cells.

Board 4×4, value placements {cell:0–15,vertical:boolean} ordered; normalize drops colliding or out-of-bounds pieces. Set candidate by cell select and orientation. Place/remove last; complete means all 16 cells occupied. Candidate is local view state, not form value.

API and import: [component guide](../../controls/domino-jig/README.md), [typed declaration](../../controls/domino-jig/index.d.ts), [two-instance form demo](../../controls/domino-jig/demo.html).

## Automaton Gate

Enter a real sequence of A/B rehearsal cues. The puppet traverses the three-stage carved gate based on the deterministic automaton that recognizes the suffix ABA.

Uppercase A/B only, maximum 24 accepted characters. Four states 0,1,2,3 track longest suffix matching prefix of ABA; state3 is accepting. Native textarea, buttons append, clear. Invalid characters are normalized away; no code evaluation.

API and import: [component guide](../../controls/automaton-gate/README.md), [typed declaration](../../controls/automaton-gate/index.d.ts), [two-instance form demo](../../controls/automaton-gate/demo.html).

## Parcel Nest

Choose actual wooden parcel sizes and pack them into fixed ten-unit crates. Each parcel appears in its real first-fit crate, opening a new crate only when necessary.

At most eight integer parcel sizes 1–10, in insertion order. First-fit (not optimal) scans existing crates in order for sufficient remaining capacity. Add, remove last, clear; derived bins preserve insertion order.

API and import: [component guide](../../controls/parcel-nest/README.md), [typed declaration](../../controls/parcel-nest/index.d.ts), [two-instance form demo](../../controls/parcel-nest/demo.html).

## Gear Coupler

Set both tooth counts and handwheel position; a separate pair of brass gear images rotates in opposing directions and the actual ideal gear ratio and driven phase update.

Driver and driven tooth counts 12–60; driver angle 0–359 degrees. Ideal external gear ratio driver/driven; driven angle is negative driver angle times ratio modulo 360. Educational phase model, not mechanical clearance or physical gear design.

API and import: [component guide](../../controls/gear-coupler/README.md), [typed declaration](../../controls/gear-coupler/index.d.ts), [two-instance form demo](../../controls/gear-coupler/demo.html).

## Native lifecycle

The host owns its shadow root and ElementInternals. Connected listeners carry an AbortController signal and are removed on disconnect. On reconnect the actual state survives, handlers bind once. Disabled controls and disabled ancestor fieldsets omit the entry from FormData. The default baseline is restored when the containing form resets. Values are defensive copies, and custom events carry cloned old/new values. Input and change are emitted once per accepted meaningful edit; raw shadow input/change is stopped before it can duplicate those events. The optional label slot and named CSS parts support integration without querying internal implementation.
