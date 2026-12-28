# Public local control contracts

The initial six dependency-free ES modules, distinct custom-element tags, inline templates/styles/art, independent instances and form-associated native state. Modern ElementInternals-capable browsers expected; host owns actual external application action.

| Tag | State and API | Composed change detail |
|---|---|---|
| tw-puppet-salute | checked, value on/off, disabled | value, checked, previous |
| tw-thread-tension | integer value 0–100, disabled | value, previous; distinct threadwing-input and threadwing-change |
| tw-scene-cradle | value bird/moon/mask, disabled | value, previous |
| tw-cue-clamp | checked, value set/released, disabled | value, checked, previous |
| tw-prop-rail | value distinct four-element array, disabled | value, previous cloned arrays |
| tw-curtain-wind-timer | duration 5–60 seconds, elapsed readonly ms, running readonly, value elapsed whole seconds, start/pause/reset/disabled | action start/pause/reset/finish/duration, elapsed/running/duration/value |

All change events bubble and are composed. Programmatic property writes generally silent, timer explicit transition methods emit events. Form values on/off, numeric string, scene slug, set/released, JSON order, elapsed whole seconds. Disabled host/fieldset disables controls and omits form values. Reset restores initial first-connected state.

- Invalid range/duration/option normalizes to bounded default.
- Hold progress not committed checked state. Early release, moving away, focus/capture loss/Escape, disabled or disconnect cancel. Confirm after actual 850 ms; explicit release reverses.
- Rail getter cloned, event arrays cloned. Boundary moves disabled. Alt+arrow keyboard moves selected prop.
- Timer monotonic performance.now; disconnect/disable silently freeze and stop frame scheduling. Reconnect does not restart. Completion once; reset clears elapsed.

Candidate declarations supplied but not compiled. See component-specific README and actual browser fixture; do not claim unsupported runtime or installed versions.

## Expansion contracts

[Folio B](folio-b/CONTRACTS.md) · [Folio C](folio-c/CONTRACTS.md) · [Folio D](folio-d/CONTRACTS.md) are verified live. [Folio E](folio-e/CONTRACTS.md) adds eight verified live state contracts. Per-control guides and declarations remain the exact source reference.

[Folio F](folio-f/CONTRACTS.md) adds eight verified live state contracts.

[Folio G](folio-g/CONTRACTS.md) adds eight verified live state contracts.

[Folio H](folio-h/CONTRACTS.md) adds eight verified live state contracts.

## Folio I verified live
Eight new form-associated custom elements cover stable priority, lossless run encoding, synthetic check digits, monotonic stopwatch/laps, constrained allocation, circular pointer angle, Unicode token indexing, and deterministic LCS. All have cloned value assignments, form state and native event contracts; see [actual APIs](folio-i/CONTRACTS.md).


## Folio J verified live
Folio J introduces graph connectivity, minimum exact token change, recurring offsets, factorial permutation rank, domino tiling, finite-state recognition, first-fit packing and ideal gear phase. Each host uses JSON value, native forms and cloned bubbling event snapshots. See [contracts](folio-j/CONTRACTS.md).


## Folio K verified live
Folio K introduces nested-symbol validation, triangle construction, flood fill, maximum bipartite pairing, prefix-sum range query, modular congruence, lower-bound search and weighted stencil. Each host provides native JSON form value and cloned bubbling state events. See [contracts](folio-k/CONTRACTS.md).


## Folio L verified live
Folio L introduces decimal carries, reflection symmetry, directed dependency order, optimal prefix coding, affine transformation, quartile summary, Latin pattern conflicts and circular retention. Each host provides native JSON form value and cloned state events. See [contracts](folio-l/CONTRACTS.md).


## Folio M verified live
Folio M introduces weighted shortest route, finite cellular evolution, prime sieve inspection, explicit two-source sequence interleave, maximum contiguous score, monotonic grid path count, paired-point descriptive correlation and circular elimination order. See [contracts](folio-m/CONTRACTS.md).


## Folio N verified live
Folio N introduces ordered alpha compositing, local dictionary segmentation, category aggregation, minimum lane allocation, fictional ranked scene selection, basic six-dot letter patterns, exact 3×3 determinant and complex product geometry. See [contracts](folio-n/CONTRACTS.md).


## Folio O verified live
Folio O introduces exact convex hull geometry, constrained prop optimization, finite-state mass transitions, legal disc transfer, run-clue row validation, 2×2 matrix product, local action key preview/conflict and two-byte endian order. See [contracts](folio-o/CONTRACTS.md).


## Folio P verified live
Folio P introduces actual quoted-record parsing, LRU retention, nearest-point metrics, real polynomial roots, binary tree traversal, bounded graph maximum flow, binary16 decoding and directional word matches. See [contracts](folio-p/CONTRACTS.md).


## Folio Q verified live
Folio Q adds Horner evaluation, rectangular matrix sums, integer partitions, line intersections, Gray representations, circle chord lengths, canonical Roman numeral tokens and exact sequence periods. See [contracts](folio-q/CONTRACTS.md).
