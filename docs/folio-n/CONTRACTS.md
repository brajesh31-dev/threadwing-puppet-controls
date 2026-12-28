# Folio N · native runtime contracts

Eight newly implemented native form-associated controls, independent and dependency-free. The eight Folio N controls are verified by actual hosted browser and Pages deployment, bringing the verified live total to 110; independent live visual review subsequently confirmed Determinant Slate and Layer Laminate interaction and companion isolation. Every visual effect is computed from actual state.

## Layer Laminate

Adjust two actual glaze opacities and their stacking order. The ivory paper panel displays a true source-over composite, with the separate glass clip marking the front layer.

Fixed opaque base RGB (236,220,183), amber source (178,65,45), blue source (46,92,120), alpha integers 0–100. Source-over RGB channels computed in stacking order, rounded only at final output. No real pigment or optical measurement.

Native API and local import: [component guide](../../controls/layer-laminate/README.md), [typed declaration](../../controls/layer-laminate/index.d.ts), [two-instance demo](../../controls/layer-laminate/demo.html).

## Token Segmentation

Enter a bounded local label string and choose permitted dictionary tokens. The paper strip shows a real minimum-token segmentation when possible; the separate cutter aligns with the first actual break.

Source lower-case a–z only, maximum 24 characters. Dictionary [cord,co,rd,map,pin,maple,leaf,le,af] selected by nine-bit mask; dynamic programming chooses fewest tokens, ties lexical joined sequence. Empty string succeeds as empty; impossible nonempty source sets native custom validity.

Native API and local import: [component guide](../../controls/token-segmentation/README.md), [typed declaration](../../controls/token-segmentation/index.d.ts), [two-instance demo](../../controls/token-segmentation/demo.html).

## Group Ledger

Edit four local material records and their signed units. The slate ledger computes actual counts and signed totals by category, with a brass marker moving to the most populated group.

Four records with group oak, linen or brass and whole units −9 to 9. Summary keeps all three fixed categories, including empty groups. Marker chooses highest record count, ties in order oak, linen, brass. Local abstract units, not currency.

Native API and local import: [component guide](../../controls/group-ledger/README.md), [typed declaration](../../controls/group-ledger/index.d.ts), [two-instance demo](../../controls/group-ledger/demo.html).

## Track Allocator

Set four actual rehearsal intervals. The green rail assigns each to the first available non-overlapping lane; the minimum number of lanes and true interval placement update.

Four nonempty half-open integer ranges [start,end) inside 0–12; start 0–11, end 1–12. Normalization raises end to at least start+1. Sort by start then source order, reuse the first lane whose last end ≤ start, otherwise allocate a new lane. Touching endpoints share a lane.

Native API and local import: [component guide](../../controls/track-allocator/README.md), [typed declaration](../../controls/track-allocator/index.d.ts), [two-instance demo](../../controls/track-allocator/demo.html).

## Scene Choice

Rank three fictional stage scenes on five local rehearsal cards. The tally panel computes an actual transfer round and identifies the remaining chosen scene; the stamp moves to its column.

Five complete rankings of M moon, F forest, H harbor. Count highest active preference; majority is more than half (3 of 5). Otherwise remove least-count scene; ties remove the last in fixed order M,F,H. Transfer preferences until a winner. Fictional local selection, not a real election.

Native API and local import: [component guide](../../controls/scene-choice/README.md), [typed declaration](../../controls/scene-choice/index.d.ts), [two-instance demo](../../controls/scene-choice/demo.html).

## Dot Cell

Choose a basic uncontracted English Braille letter or edit six actual dot positions. The embossed paper cell shows the real Unicode pattern and its matching basic letter, with the separate punch following the highest active dot.

Mask 0–63; dot numbers 1–3 left column top-down and 4–6 right column top-down. Basic English A–Z uncontracted letter patterns only. Unknown/multimarker patterns remain custom; no translation or accessibility-device claim.

Native API and local import: [component guide](../../controls/dot-cell/README.md), [typed declaration](../../controls/dot-cell/index.d.ts), [two-instance demo](../../controls/dot-cell/demo.html).

## Determinant Slate

Edit nine actual small values. The slate computes an exact determinant and the three signed first-row cofactor terms; a brass clamp marks negative, zero or positive orientation.

Nine row-major integers −3 through 3. Determinant via first-row cofactor expansion. Exposes signed cofactors, signed terms and exact sum; zero singular state is valid. Educational arithmetic only.

Native API and local import: [component guide](../../controls/determinant-slate/README.md), [typed declaration](../../controls/determinant-slate/index.d.ts), [two-instance demo](../../controls/determinant-slate/demo.html).

## Complex Plane

Set two abstract complex numbers. Their true product is plotted as an actual vector on the wooden plane; the separate brass compass pointer turns toward its computed direction.

Four integers a,b,c,d in −3..3 for z=a+bi, w=c+di. Product (ac−bd, ad+bc), modulus hypot, argument atan2 in degrees; null argument at zero. Uniform coordinate scale and descriptive arithmetic only.

Native API and local import: [component guide](../../controls/complex-plane/README.md), [typed declaration](../../controls/complex-plane/index.d.ts), [two-instance demo](../../controls/complex-plane/demo.html).

## Native lifecycle

Each element owns its shadow root and ElementInternals. Connected event listeners use AbortController and are removed on disconnect; reconnect preserves state without duplicate handlers. Accepted edits emit one native input/change pair and a bubbling composed custom event carrying independent previous/current snapshots. Underlying raw shadow input/change propagation is stopped. Disabled host or fieldset omits its JSON form entry; reset is silent. Token Segmentation explicitly sets native custom validity when the nonempty local string cannot be segmented. Singular determinants, undefined zero argument, unknown six-dot patterns and empty groups remain valid documented state.
