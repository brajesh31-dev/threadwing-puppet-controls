# Folio M · native runtime contracts

Eight newly implemented independent form-associated controls, all local and dependency-free. All eight Folio M controls are verified live, bringing the total to 102 after the hosted browser and Pages gates. Every visual effect is computed from canonical state; programmatic writes are silent.

## Route Stage

Set local connection costs between five prop labels and select endpoints. The brass carriage moves along the route-length rail as the actual cheapest route is highlighted; separate cords register to the real graph nodes.

Five labels A–E; seven undirected links AB, AC, BD, CD, BC, CE, DE; cost 0 disables edge, 1–9 enables weight. Dijkstra chooses minimum cost and lexical path on equal totals. Source=destination costs zero, disconnected returns null. Not real navigation.

API and source: [component guide](../../controls/route-stage/README.md), [declaration](../../controls/route-stage/index.d.ts), [two-instance demo](../../controls/route-stage/demo.html).

## Life Stencil

Edit a sixteen-cell stencil and advance one actual cellular generation. The separately painted dibber follows the first predicted birth (or first removal if no birth); each living cell is derived from the rule, not a visual preset.

Four-by-four finite nonwrapping board, row-first mask 0–65535, generation 0–999. Moore neighborhood (eight neighbors): birth exactly three, survive two or three, otherwise empty. Step computes next mask and increments generation; editing or clearing resets generation.

API and source: [component guide](../../controls/life-stencil/README.md), [declaration](../../controls/life-stencil/index.d.ts), [two-instance demo](../../controls/life-stencil/demo.html).

## Prime Plate

Set a bounded local integer limit and inspect one number. The plate marks actual primes and composites; the separate brass punch moves along a lower numeric inspection rail and reports the selected number’s smallest prime divisor.

Limit 2–30, inspection 2–limit. Eratosthenes sieve marks primes; the least prime divisor of each inspected number is returned, equal to the number itself for prime. Educational number analysis only.

API and source: [component guide](../../controls/prime-plate/README.md), [declaration](../../controls/prime-plate/index.d.ts), [two-instance demo](../../controls/prime-plate/demo.html).

## Interleave Rail

Edit two bounded symbolic strings and an A/B pull pattern. Each pull consumes the next actual source character; the shuttle moves across the produced output and identifies an overrun.

Two source strings at most 10 Unicode code points each; pattern at most 20 uppercase A/B characters. Each pull consumes the next source code point, in order. Stop at first exhausted-source overrun with zero-based index; show remaining source suffixes. Incomplete pattern is a valid draft, overrun sets native custom validity.

API and source: [component guide](../../controls/interleave-rail/README.md), [declaration](../../controls/interleave-rail/index.d.ts), [two-instance demo](../../controls/interleave-rail/demo.html).

## Best Span

Edit six signed local rehearsal scores. The actual highest-sum contiguous nonempty span is highlighted on the dark tray; a brass slider moves to that span’s midpoint.

Six integers −9 through 9; choose a nonempty contiguous interval with maximum sum. Ties choose earliest start, then earliest end. All-negative inputs still select one cell. This is abstract local scores, not money.

API and source: [component guide](../../controls/best-span/README.md), [declaration](../../controls/best-span/index.d.ts), [two-instance demo](../../controls/best-span/demo.html).

## Path Count Loom

Toggle obstacles in a four-by-four local board. Every cell displays the actually computed count of routes from the first square using only right and down moves; the brass tag follows the destination count.

Sixteen row-first obstacle bits, mask 0–65535. Paths start at cell0 and end cell15; only right or down, blocked tile contributes zero. Each open tile receives sum of routes from left and above, with open origin initialized to one. The maximum unobstructed destination count is twenty.

API and source: [component guide](../../controls/path-count-loom/README.md), [declaration](../../controls/path-count-loom/index.d.ts), [two-instance demo](../../controls/path-count-loom/demo.html).

## Scatter Frame

Edit four actual paired coordinates. The original frame plots each point at its true coordinate and the separate brass dot follows their computed centroid; the Pearson correlation is shown when defined.

Four [x,y] pairs, each integer 0–10. Mean centroid is arithmetic average of each axis. Pearson r is signed centered-product sum divided by the square root of both centered-square sums; null if either axis has zero variation. Local descriptive mathematics, not prediction.

API and source: [component guide](../../controls/scatter-frame/README.md), [declaration](../../controls/scatter-frame/index.d.ts), [two-instance demo](../../controls/scatter-frame/demo.html).

## Elimination Carousel

Select a ring size and count step, then advance the circular rehearsal sequence. Actual counted-out labels disappear from the ring; the brass pointer identifies the next label and final remaining label.

Ring size 3–8, step 1–8, turn 0–size−1. Josephus-style counting from index0; remove each step-th label, resume from following index. The order includes final remaining label as last entry. Next/previous traverse the deterministic prefix; changing size/step resets turn. Fictional labels only.

API and source: [component guide](../../controls/elimination-carousel/README.md), [declaration](../../controls/elimination-carousel/index.d.ts), [two-instance demo](../../controls/elimination-carousel/demo.html).

## Shared lifecycle

Each HTMLElement owns its shadow root and ElementInternals, and connected event listeners use AbortController. Disconnect binds no duplicate listeners on reconnect; accepted edits emit one native input/change pair and a bubbling composed custom event carrying independent snapshots. Native disabled host or ancestor fieldset omits its JSON form value, while reset restores initial state silently. Interleave Rail explicitly sets native custom validity on source overrun; an incomplete pattern remains a valid draft. No route is a valid absence, not a form error. All other controls preserve documented valid no-result states.
