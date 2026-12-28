# Folio L · native runtime contracts

Eight new independent form-associated controls, all local and dependency-free. The eight Folio L controls are verified live, bringing the total to 94 after hosted browser and Pages gates. Every effect is derived from canonical state; programmatic writes are silent.

## Carry Rack

Edit two whole local counts. The paper rack shows the real decimal addition columns and outgoing carries, with a brass pointer moving to the highest carried column.

Two whole integers 0–999; addition is exact. The columns are units, tens, hundreds and result-overflow thousands. Each column returns both input digits, incoming carry, result digit and outgoing carry. Educational integer arithmetic, not currency.

API and import: [component guide](../../controls/carry-rack/README.md), [typed declaration](../../controls/carry-rack/index.d.ts), [two-instance form demo](../../controls/carry-rack/demo.html).

## Mirror Stencil

Edit a sixteen-cell pattern and choose its reflection axis. Actual mismatched pairs glow on the slate; mirror repair copies the canonical half of the board to its reflected counterpart.

Mask 0–65535, row-first four-by-four; axis vertical left/right, horizontal top/bottom or main diagonal. Each unordered reflected pair is counted once; cells on the diagonal are invariant. Repair copies the lower-index cell to its partner, then symmetry is exact.

API and import: [component guide](../../controls/mirror-stencil/README.md), [typed declaration](../../controls/mirror-stencil/index.d.ts), [two-instance form demo](../../controls/mirror-stencil/demo.html).

## Precedence Loom

Toggle actual before/after dependencies between four workshop labels. The directed threads produce a real deterministic topological ordering; unresolved nodes are identified if dependencies cycle.

Twelve directed edges A→B, A→C, A→D, B→A…D→C in row-first order excluding self. Value mask 0–4095. Kahn removes the lowest available label first; the unresolved remainder includes cycle members and downstream blocked labels. Never claim unresolved nodes are all cycle members.

API and import: [component guide](../../controls/precedence-loom/README.md), [typed declaration](../../controls/precedence-loom/index.d.ts), [two-instance form demo](../../controls/precedence-loom/demo.html).

## Huffman Tree

Set four local symbolic frequencies. The thread tree shows a deterministic minimum-weight merge; each actual prefix-free binary code and weighted code length updates.

Frequencies A–D from 0–9; zero excludes a symbol. Repeatedly merge lowest weights, ties by sorted lexical leaf keys; left edge 0 and right 1. Single symbol uses code 0; zero symbols yield empty codes and zero cost. Local educational prefix coding; no remote data.

API and import: [component guide](../../controls/huffman-tree/README.md), [typed declaration](../../controls/huffman-tree/index.d.ts), [two-instance form demo](../../controls/huffman-tree/demo.html).

## Affine Jig

Adjust two signed scales, shear and translation of an abstract unit square. The real transformed parallelogram and signed area are plotted, including collapsed and reflected shapes.

Scale X/Y, shear and translation X/Y each integer −2 to 2. For the fixed unit square vertices (0,0),(1,0),(1,1),(0,1), map (x,y) to (sx*x+shear*y+tx,sy*y+ty). Signed area equals sx*sy; zero is valid collapsed state, negative is reflection.

API and import: [component guide](../../controls/affine-jig/README.md), [typed declaration](../../controls/affine-jig/index.d.ts), [two-instance form demo](../../controls/affine-jig/demo.html).

## Quartile Press

Edit seven actual values. A real box-and-whisker plot gives minimum, lower quartile, median, upper quartile and maximum; the brass slider follows the median.

Seven integers 0–20. Sort ascending. For seven samples, min is index0, lower quartile index1, median index3, upper quartile index5, max index6 (median excluded from each half). Ties retained; quartile method defined explicitly.

API and import: [component guide](../../controls/quartile-press/README.md), [typed declaration](../../controls/quartile-press/index.d.ts), [two-instance form demo](../../controls/quartile-press/demo.html).

## Latin Folio

Fill a local four-by-four Latin pattern. The proof stamp follows the first conflicting row; duplicate symbols in any row or column are identified, and a complete conflict-free square is recognized.

Sixteen row-first values 0–4, with zero empty. Conflicts are all nonzero cells sharing the same symbol in a row or column. Complete means no zeros and no conflicts. Duplicate conflicts set native custom validity; a partial conflict-free square is a valid draft.

API and import: [component guide](../../controls/latin-folio/README.md), [typed declaration](../../controls/latin-folio/index.d.ts), [two-instance form demo](../../controls/latin-folio/demo.html).

## Cycle Spool

Write a numeric workshop tag into the rotating four-slot spool. Real bounded circular retention overwrites the oldest tag when full, and the winding arm points to the exact next slot.

Items are the oldest-to-newest last four integers 0–99, cursor is the next physical slot 0–3. Non-full normalization chooses cursor equal to size; full allows any cursor. Write appends the number, evicts oldest if necessary and advances cursor modulo four; clear resets empty state.

API and import: [component guide](../../controls/cycle-spool/README.md), [typed declaration](../../controls/cycle-spool/index.d.ts), [two-instance form demo](../../controls/cycle-spool/demo.html).

## Native lifecycle

The host owns its shadow root and ElementInternals. Connected listeners use an AbortController; disconnect removes handlers. Reconnect retains actual state without duplicate events. Programmatic assignment and reset are silent; user changes produce native input/change and a composed custom event with defensive old/new copies. Underlying raw shadow input/change propagation is stopped rather than duplicated. Disabled hosts and disabled ancestor fieldsets omit native form entries. Latin Folio flags actual duplicate-symbol conflicts as native custom validity, but conflict-free partial drafts remain valid. The other controls allow their documented no-result or blocked states.
