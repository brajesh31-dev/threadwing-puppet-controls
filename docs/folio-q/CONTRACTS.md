# Folio Q · native runtime contracts

Eight new dependency-free form-associated controls; 126 previous verified live, 134 implemented pending hosted gates. Every moving part follows actual state.

## Horner Rack

Evaluate a bounded cubic with its real Horner intermediate accumulators; a brass nib tracks the final accumulator on a signed scale.

Four integer coefficients, descending powers, −2..2; integer x −3..3. Intermediate accumulator starts at leading coefficient then multiplies by x and adds the next coefficient. Result equals actual cubic evaluation; bounds −80..80. Educational local arithmetic.

Native API: [guide](../../controls/horner-rack/README.md), [declaration](../../controls/horner-rack/index.d.ts), [two-instance demo](../../controls/horner-rack/demo.html).

## Window Sum Slate

Move a rectangular inspection window through a four-by-four matrix; exact selected sum, count and actual illuminated cells follow its bounds.

Fixed matrix [[3,-1,2,4],[0,5,-2,1],[2,3,4,-1],[1,0,2,6]]. Row and column bounds inclusive, zero-based 0..3 and normalized to noncrossing. Sum and count computed from the real selected rectangle. Local sample data only.

Native API: [guide](../../controls/window-sum-slate/README.md), [declaration](../../controls/window-sum-slate/index.d.ts), [two-instance demo](../../controls/window-sum-slate/demo.html).

## Partition Tower

Select a small integer and a largest permitted part; the actual number of unordered positive partitions appears and a fabric carriage slides to that count.

Integer n 0..12, largest permitted part 1..12. Count unordered multisets of positive integers summing to n with each part at most cap. Empty partition counts once for n=0. Dynamic program uses increasing part sizes; examples return first four descending partitions.

Native API: [guide](../../controls/partition-tower/README.md), [declaration](../../controls/partition-tower/index.d.ts), [two-instance demo](../../controls/partition-tower/demo.html).

## Line Crossing

Set slopes and intercepts of two local lines; a brass crosshair physically tracks their exact intersection, or parks for parallel and coincident lines.

Two lines y=m·x+b with integer m,b −3..3. Distinct slopes yield x=(b₂−b₁)/(m₁−m₂) and y=m₁·x+b₁. Equal slopes classify parallel or coincident. Plot covers x −6..6 and y −6..6; off-window points park with actual coordinates still visible.

Native API: [guide](../../controls/line-crossing/README.md), [declaration](../../controls/line-crossing/index.d.ts), [two-instance demo](../../controls/line-crossing/demo.html).

## Gray Code Rail

Edit an unsigned byte or its reflected Gray code; both actual bit rows update and a ruby slider locates the Gray numeric value.

Unsigned 0..255 binary input. Reflected Gray encoding n XOR (n shifted right one). Gray edits decoded by cumulative XOR of shifted words. Neighboring binary values differ in exactly one Gray bit. Display is local educational binary representation.

Native API: [guide](../../controls/gray-code-rail/README.md), [declaration](../../controls/gray-code-rail/index.d.ts), [two-instance demo](../../controls/gray-code-rail/demo.html).

## Circle Chord

Set a circle radius and a signed horizontal chord height. The physical brass pointer tracks the real chord midpoint while the slate shows its calculated length.

Integer radius 1..10; signed integer height −10..10. Valid chord when |height| ≤ radius, length 2√(radius²−height²), tangencies have length zero. Outside circle is a valid no-chord local state. No physical or safety measurement.

Native API: [guide](../../controls/circle-chord/README.md), [declaration](../../controls/circle-chord/index.d.ts), [two-instance demo](../../controls/circle-chord/demo.html).

## Roman Tablet

Edit a local integer and a physical stamp marks the scale while the tablet presents its canonical Roman numeral and actual subtractive tokens.

Integer 1..3999. Canonical modern Roman convention, descending values M,CM,D,CD,C,XC,L,XL,X,IX,V,IV,I; greedy subtractive encoding. Readonly tokens retain their numeric contributions. No historical date or archival claim.

Native API: [guide](../../controls/roman-tablet/README.md), [declaration](../../controls/roman-tablet/index.d.ts), [two-instance demo](../../controls/roman-tablet/demo.html).

## Sequence Period

Edit a bounded alphabetic local sequence; a woven shuttle moves to the end of its true smallest repeating block and repeated groups appear distinctly.

Uppercase A–F, maximum 12 characters. Exact period is smallest positive divisor of length whose repeated initial block equals the whole sequence; aperiodic sequence has its own length, empty period 0. No network or external text.

Native API: [guide](../../controls/sequence-period/README.md), [declaration](../../controls/sequence-period/index.d.ts), [two-instance demo](../../controls/sequence-period/demo.html).

## Lifecycle and serialization

Each host owns its shadow root and ElementInternals; connected listeners are scoped to AbortController, disconnected listeners are removed, and reconnect preserves state. Accepted user changes emit one native input/change pair and one bubbling composed threadwing-change event with cloned independent snapshots. Disabled host or fieldset omits JSON FormData; reset restores the initial value silently. All inputs clamp or normalize documented bounds. No chord, parallel/coincident lines and an empty sequence are legitimate local states with textual outputs.
