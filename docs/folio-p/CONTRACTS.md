# Folio P · native runtime contracts

Eight newly implemented native form-associated controls, independent and dependency-free. The verified live collection count is 126 following the successful hosted checks. Every visual effect derives from actual state.

## Delimited Folio

Edit a bounded local record and select its separator. The actual parsed fields appear on paper, with a brass opener aligned to the first real separator.

One local delimited record, maximum 40 Unicode code points; separator comma, semicolon or vertical bar. Unquoted fields may not contain quote; quoted fields use double quotes and doubled quote escapes, after closing quote only separator/end is valid. CR/LF invalid. Empty fields retained. Invalid record sets native custom validity.

Native API and local source: [component guide](../../controls/delimited-folio/README.md), [typed declaration](../../controls/delimited-folio/index.d.ts), [two-instance demo](../../controls/delimited-folio/demo.html).

## Recency Rack

Choose a local cache capacity and touch fictional labels. The rack retains only the most recently touched labels, actually promotes reused entries, and evicts the least recent when full.

Capacity 1–4; unique labels A–F ordered newest to oldest. Touch existing label moves it to front; touching fresh inserts at front and truncates tail to capacity. Capacity reduction drops oldest. No network, storage service or private data.

Native API and local source: [component guide](../../controls/recency-rack/README.md), [typed declaration](../../controls/recency-rack/index.d.ts), [two-instance demo](../../controls/recency-rack/demo.html).

## Nearest Beacon

Edit four paired points and a target, then select a distance metric. Real distances determine the nearest point, highlighted by a connecting line and a separately painted brass nib.

Four local integer coordinate pairs 0–10, target same bound. Euclidean squared distance or Manhattan distance; exact ties select lower input index. Displays actual distances (Euclidean square-root, Manhattan integer). Not real-world navigation or measurement.

Native API and local source: [component guide](../../controls/nearest-beacon/README.md), [typed declaration](../../controls/nearest-beacon/index.d.ts), [two-instance demo](../../controls/nearest-beacon/demo.html).

## Quadratic Press

Edit three local polynomial coefficients. The slate draws the actual curve and real roots where they enter its window; a brass point follows the first real root or parks when no root lies in view.

Integer coefficients a,b,c −3..3. If a≠0 use discriminant b²−4ac and real roots sorted ascending; a=0 gives linear/constant cases. Null roots means all real numbers, [] means none. Plot x −3 through 3, y dynamically fitted symmetric scale, descriptive educational math.

Native API and local source: [component guide](../../controls/quadratic-press/README.md), [typed declaration](../../controls/quadratic-press/index.d.ts), [two-instance demo](../../controls/quadratic-press/demo.html).

## Traversal Stand

Enable or disable actual child links in a seven-node local binary tree and choose a traversal. The real visit order updates, with the shuttle following the final visited node on the lower rail.

Root A; fixed edges AB, AC, BD, BE, CF, CG in that bit order. Descendant nodes are included only when their parent remains reachable from root. Preorder, inorder, postorder and level order traverse enabled children with left before right. No real external filesystem or hierarchy.

Native API and local source: [component guide](../../controls/traversal-stand/README.md), [typed declaration](../../controls/traversal-stand/index.d.ts), [two-instance demo](../../controls/traversal-stand/demo.html).

## Flow Loom

Adjust capacities on a fictional five-node path network. Real augmenting paths compute the exact maximum local flow and the source-side cut; cords show actual used/capacity values.

Directed acyclic graph SA, SB, AB, AC, BC, BT, CT with integer capacities 0–5. Edmonds-Karp residual breadth-first augmentations; returns maximum integral value, original edges’ used flow and residual reachable source-side cut. Pure educational graph model, no real network control.

Native API and local source: [component guide](../../controls/flow-loom/README.md), [typed declaration](../../controls/flow-loom/index.d.ts), [two-instance demo](../../controls/flow-loom/demo.html).

## Half Float Rail

Edit the actual sixteen-bit half-precision word or its sign, exponent and fraction fields. The paper rail highlights the three bit groups and reports the exact decoded classification and finite value.

Unsigned word 0–65535; bit15 sign, bits10–14 exponent, bits0–9 fraction. IEEE-754 binary16: exp0 fraction0 signed zero; exp0 nonzero subnormal ±fraction·2^−24; exp31 infinity/NaN classification; otherwise ±(1+fraction/1024)·2^(exp−15). Nonfinite cases use null numeric value. Educational local representation.

Native API and local source: [component guide](../../controls/half-float-rail/README.md), [typed declaration](../../controls/half-float-rail/index.d.ts), [two-instance demo](../../controls/half-float-rail/demo.html).

## Word Grid

Enter a bounded local word and the actual four-by-four letter grid reveals every match in eight straight directions. The brass lens moves to the first matching start cell.

Fixed rows CORD / MAPE / PINL / LEAF. Query uppercase A–Z only, max four characters. Every matching straight line in eight directions without wrapping is returned as ordered cell indices; one-character query counts each matching cell once. Empty query has no matches. No external lookup.

Native API and local source: [component guide](../../controls/word-grid/README.md), [typed declaration](../../controls/word-grid/index.d.ts), [two-instance demo](../../controls/word-grid/demo.html).

## Native lifecycle

Each host owns its shadow root and ElementInternals, with connected listeners controlled by AbortController and removed when disconnected. Reconnect preserves actual state without duplicate listeners. Accepted user edits emit one native input/change pair and a bubbling composed custom event containing independently cloned snapshots. Underlying raw shadow input/change propagation is stopped. Disabled host or ancestor fieldset omits the JSON FormData entry; reset restores initial state silently. Delimited Folio sets custom form validity on invalid quote syntax or line breaks, with the actual source field as the anchor. Empty caches, no roots, no words, disconnected flow and nonfinite binary16 classification remain valid documented local values.
