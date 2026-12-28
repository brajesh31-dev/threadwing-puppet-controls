# Threadwing Puppet Controls

Small actions, physical consequences. An original native control library staged in a hand-worked marionette workshop. Carved beech, pinned brass joints, woven cords, fabric and painted scenery make the **moving object itself** the interface. Not a static card library; one hundred and ten implemented objects carry one hundred and ten different local state contracts.

**Roadmap target: 219. Implemented: 110. Verified live: 102. Registry releases/packages: 0.** The target was selected once. Folios A–D are the thirty-control verified foundation. Folio E adds eight verified live controls. Folio F adds eight original verified live controls. Folio G adds eight original verified live controls. Folio H adds eight verified live mechanisms. Folio I adds eight reconstructed original native controls, verified live. Folio J adds eight further verified live mechanisms. Folio K adds eight additional verified live controls. Folio L adds eight more verified live original mechanisms. Folio M adds eight additional verified live controls. The target is not yet built.

[Live workshop preview](https://brajesh31-dev.github.io/threadwing-puppet-controls/) · [Source gallery](index.html) · [Design](docs/DESIGN.md) · [Native API](docs/API.md) · [Motion](docs/MOTION.md) · [Test evidence](docs/TESTING.md) · [Artwork provenance](art/provenance.json)

## Explore the mechanisms

The foundation workshop objects derive from an original transparent image-generated sprite atlas: seventeen transparent WebP source layers were cropped and converted without external images or reused franchise content. Later folios each add original separately documented material layers. Separate object layers move to make state legible. Unlike a screenshot, the arm lifts only as the switch changes, the weight shifts height when the range changes, and a reordered prop has a different real serializable position.

| Control | Actual functional model | Moving object | Standalone |
|---|---|---|---|
| Puppet Salute | Boolean switch, form value, reflected checked state | pinned arm rises, crossbar twists and connected cord shortens | [Demo](controls/puppet-salute/demo.html), [API](controls/puppet-salute/README.md) |
| Thread Tension | 0–100 integer range, native intermediate/commit events | wheel/spool rotate, rope and weight follow value | [Demo](controls/thread-tension/demo.html), [API](controls/thread-tension/README.md) |
| Scene Cradle | mutually exclusive bird, moon or mask with roving keyboard focus | scenery carriage slides under drapes | [Demo](controls/scene-cradle/demo.html), [API](controls/scene-cradle/README.md) |
| Cue Clamp | 850 ms deliberate hold, early release/move-away/Escape/blur/disconnect cancellation and reversal | cord/tassel retract and clamp settles | [Demo](controls/cue-clamp/demo.html), [API](controls/cue-clamp/README.md) |
| Prop Rail | four unique props, actual reordered cloned arrays and focus | real DOM order with FLIP animation | [Demo](controls/prop-rail/demo.html), [API](controls/prop-rail/README.md) |
| Curtain Wind Timer | monotonic local duration/start/pause/resume/reset and completion | winding spool and curtains follow actual elapsed | [Demo](controls/curtain-wind-timer/demo.html), [API](controls/curtain-wind-timer/README.md) |


### Folio B: eight additional verified live workshop mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Bobbin Stepper | Step a bounded count of decorative coils; a real stack grows around a carved bobbin, with separate increment and decrement controls. | [Demo](controls/bobbin-stepper/demo.html) · [API](controls/bobbin-stepper/README.md) |
| Joint Window | Select a noncrossing interval by moving two brass stop markers. Both actual values govern the open length between independent stage joints. | [Demo](controls/joint-window/demo.html) · [API](controls/joint-window/README.md) |
| Pose Rack | Choose up to two decorative puppet poses; each checked puppet physically rises in its own rack, unavailable options stay out of the actual multi-selection. | [Demo](controls/pose-rack/demo.html) · [API](controls/pose-rack/README.md) |
| Stage Hatch | Open the carved inspection hatch to reveal actual host-owned content. The hatch moves independently and controls an accessible slotted disclosure panel. | [Demo](controls/stage-hatch/demo.html) · [API](controls/stage-hatch/README.md) |
| Cue Ribbon | Build a short unique fictional cue sequence. Actual ribbon cards drop onto brass pegs as list entries are added; remove or undo individual edits. | [Demo](controls/cue-ribbon/demo.html) · [API](controls/cue-ribbon/README.md) |
| Mask Archive | Find hand-painted masks by the actual query and color family. Only matching props remain on the cabinet shelf; select one real identity. | [Demo](controls/mask-archive/demo.html) · [API](controls/mask-archive/README.md) |
| Cord Ledger | Allocate a conserved pool of decorative thread loops between two drawers. A transfer moves one real item; total stays fixed, both counts remain visible. | [Demo](controls/cord-ledger/demo.html) · [API](controls/cord-ledger/README.md) |
| Script Scroll | Edit a bounded fictional cue note. A parchment card physically unrolls as the actual local text grows; text length, preview and value remain native. | [Demo](controls/script-scroll/demo.html) · [API](controls/script-scroll/README.md) |


### Folio C: eight further verified live original mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Cue Timeline | Scrub through five actual rehearsal checkpoints. The independent brass carriage travels along the marked theatre rail and the active cue label updates. | [Demo](controls/cue-timeline/demo.html) · [API](controls/cue-timeline/README.md) |
| Prop Cabinet | Choose one of three actual host content chambers; the selected physical drawer moves out and the matching slotted panel becomes visible. | [Demo](controls/prop-cabinet/demo.html) · [API](controls/prop-cabinet/README.md) |
| Proof Checklist | A three-stage dependency checklist. Completing earlier proofs unlocks later stages; undoing a prerequisite clears downstream checks. Paper holes and press handle follow actual progress. | [Demo](controls/proof-checklist/demo.html) · [API](controls/proof-checklist/README.md) |
| Counterweight Balance | Configure independent decorative weights on two arms. The beam tilts by the signed moment difference; unlike cord transfer, no conserved total constrains the two independent inputs. | [Demo](controls/counterweight-balance/demo.html) · [API](controls/counterweight-balance/README.md) |
| Folio Index | Navigate an actual local seven-page booklet. The fold changes angle while the visible page and current page links change; direct selection and jumps share the current page. | [Demo](controls/folio-index/demo.html) · [API](controls/folio-index/README.md) |
| Enamel Palette | Rotate a physically rendered enamel color wheel by choosing a native radio swatch. A real selected hexadecimal color applies to host-owned CSS-variable preview. | [Demo](controls/enamel-palette/demo.html) · [API](controls/enamel-palette/README.md) |
| Cloth Comparator | Compare two original painted cloth samples by physically sliding a reveal boundary. The selected proportion is real and can be adjusted by native slider or direct endpoints. | [Demo](controls/cloth-comparator/demo.html) · [API](controls/cloth-comparator/README.md) |
| Revision Tile | Record reversible changes to an ornamental surface motif. The actual undo/redo cursor traverses a bounded history; a fresh edit after undo discards the future. | [Demo](controls/revision-tile/demo.html) · [API](controls/revision-tile/README.md) |


### Folio D: eight additional verified live mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Pegboard Layout | Fill or clear real cells in a tiny 3×3 workshop board. Each carved peg seats in its actual coordinate; the grid enforces a four-peg capacity. | [Demo](controls/pegboard-layout/demo.html) · [API](controls/pegboard-layout/README.md) |
| Shortcut Key | Capture a single local synthetic keyboard shortcut. Ivory keycaps physically settle into the typewriter display as the actual modifier and key are recorded. | [Demo](controls/shortcut-key/demo.html) · [API](controls/shortcut-key/README.md) |
| Unit Gauge | Enter a precise local model length in two units. The same canonical millimetre value is retained when units switch; the brass needle shows that actual value. | [Demo](controls/unit-gauge/demo.html) · [API](controls/unit-gauge/README.md) |
| Label Proof | Validate a short synthetic label code. The paper tag receives an ink mark only when the current value conforms to the exact local format; invalid values fail native form constraint validation. | [Demo](controls/label-proof/demo.html) · [API](controls/label-proof/README.md) |
| Workshop Sort | Choose a genuine two-level catalog branch. Changing the destination compartment resets its dependent prop choice to the first valid entry; the separate carved token seats in the matching box. | [Demo](controls/workshop-sort/demo.html) · [API](controls/workshop-sort/README.md) |
| Hanging Priority | Order four fixed rehearsal labels by actual priority. Moving an item up or down swaps it with its adjacent neighbor; every tag physically changes position in the hanging rack. | [Demo](controls/hanging-priority/demo.html) · [API](controls/hanging-priority/README.md) |
| Branch Gate | Follow a guarded three-stage local rehearsal sequence. Choose a scenery branch, explicitly acknowledge the review, then finish; backtracking resets the review guard and never accepts a skipped phase. | [Demo](controls/branch-gate/demo.html) · [API](controls/branch-gate/README.md) |
| Craft Rubric | Score three independent fictional design criteria from zero to three. Each earned carved star physically appears and the normalized aggregate of all criteria is shown. | [Demo](controls/craft-rubric/demo.html) · [API](controls/craft-rubric/README.md) |


### Folio E: eight verified live mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Calendar Leaf | Select an actual local Gregorian date from a fictional rehearsal calendar. The selected calendar cell is illuminated by the moving brass marker and the calendar changes across month boundaries. | [Demo](controls/calendar-leaf/demo.html) · [API](controls/calendar-leaf/README.md) |
| Call Clock | Set a local time-of-day label (not a timer). Two brass hands point at actual hour and minute values and carry correctly through a day boundary. | [Demo](controls/call-clock/demo.html) · [API](controls/call-clock/README.md) |
| Stage Coordinate | Set a genuine two-dimensional point on a local theatrical blocking board. Drag the wooden puppet marker or independently set labeled native sliders; both coordinates control its physical position. | [Demo](controls/stage-coordinate/demo.html) · [API](controls/stage-coordinate/README.md) |
| Bundle Check | Select single materials or whole independent bundles. Parent checkboxes show a genuine mixed selection state while drawer latches reflect none, partial or full completion. | [Demo](controls/bundle-check/demo.html) · [API](controls/bundle-check/README.md) |
| Pigment Blend | Combine two independent fictional pigment amounts with a fixed cream base. The actual computed RGB color fills a stage swatch while both original pigment jars respond to their respective amounts. | [Demo](controls/pigment-blend/demo.html) · [API](controls/pigment-blend/README.md) |
| Line Compositor | Compose a bounded local string into actual lines at a chosen column width. Brass spacers move as the line measure changes and paper preview renders the exact wrapped line output. | [Demo](controls/line-compositor/demo.html) · [API](controls/line-compositor/README.md) |
| Literal Proof | Find and replace literal text in a bounded local paper proof. The loupe moves as matches are found; preview shows the exact proposed result and Commit updates the actual source text. | [Demo](controls/literal-proof/demo.html) · [API](controls/literal-proof/README.md) |
| Outline Rack | Explore a real local expandable hierarchy of workshop labels. Opening and collapsing a branch changes its actual visible children, and selecting a leaf stores its complete path without changing independent branch expansion. | [Demo](controls/outline-rack/demo.html) · [API](controls/outline-rack/README.md) |


### Folio F: eight verified live mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Aspect Jig | Resize a real two-dimensional paper frame, with optional 2:1 aspect lock. The two dimensions remain independent when unlocked, and engaging the lock reconciles the pair. | [Demo](controls/aspect-jig/demo.html) · [API](controls/aspect-jig/README.md) |
| Fraction Wheel | Edit a genuine fraction and simplify it using its greatest common divisor. A carved dial fills the actual proportion, and reducing the pair preserves that proportion exactly. | [Demo](controls/fraction-wheel/demo.html) · [API](controls/fraction-wheel/README.md) |
| Tray Assignment | Assign three distinct carved props to three actual tray sockets. Choosing an already used socket automatically swaps its old occupant into the previous socket; the mapping remains one-to-one. | [Demo](controls/tray-assignment/demo.html) · [API](controls/tray-assignment/README.md) |
| Snap Rail | Choose a free position and a quantization increment. The brass shoe snaps to the nearest allowed division while the raw position remains separately visible and editable. | [Demo](controls/snap-rail/demo.html) · [API](controls/snap-rail/README.md) |
| Draw Cabinet | Draw each of four fictional cue labels exactly once in a reproducible seeded order. The dispenser ejects the actual next label and retains a finite exhausted state. | [Demo](controls/draw-cabinet/demo.html) · [API](controls/draw-cabinet/README.md) |
| Expression Strip | Enter a constrained local arithmetic expression. The paper receipt shows actual computed result or invalid state, with standard multiplication/division precedence and no eval or code execution. | [Demo](controls/expression-strip/demo.html) · [API](controls/expression-strip/README.md) |
| Contrast Lens | Compare two actual digital colors through a decorative optical viewer. Independent foreground/background swatch choices compute relative luminance contrast, displayed ratio and a sample. | [Demo](controls/contrast-lens/demo.html) · [API](controls/contrast-lens/README.md) |
| Margin Diff | Compare two bounded local strings with an actual contiguous-difference model. The dual paper frame highlights common prefix/suffix and the changed middle span as literal deletions and insertions. | [Demo](controls/margin-diff/demo.html) · [API](controls/margin-diff/README.md) |


### Folio G: eight verified live mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Hysteresis Gate | Move an abstract local signal through two separate thresholds. The brass latch remembers its previous state inside the intervening band, then opens or closes at the corresponding boundary. | [Demo](controls/hysteresis-gate/demo.html) · [API](controls/hysteresis-gate/README.md) |
| Response Cam | Choose a curve and move an abstract input through it. A separate brass follower rises to the real computed output and the original cam rotates based on input. | [Demo](controls/response-cam/demo.html) · [API](controls/response-cam/README.md) |
| Sample Bins | Collect up to twelve small numeric rehearsal samples. Each bead enters its real two-unit bin, and the histogram counts and arithmetic mean update on append, removal or clear. | [Demo](controls/sample-bins/demo.html) · [API](controls/sample-bins/README.md) |
| Path Puzzle | Extend a local paper-puzzle path one orthogonal neighbor at a time. The painted token moves to the actual path endpoint, visited positions are retained, and one-step backtracking removes the latest cell. | [Demo](controls/path-puzzle/demo.html) · [API](controls/path-puzzle/README.md) |
| Logic Lantern | Choose three independent Boolean inputs and a logic operation. The corresponding stage lantern glows only when the actual AND, OR or odd-parity XOR expression evaluates true. | [Demo](controls/logic-lantern/demo.html) · [API](controls/logic-lantern/README.md) |
| Overlap Rail | Compare two independent bounded intervals on a fictional cue rail. The two cloth strips physically span their own ranges, and the highlighted region is the actual intersection length. | [Demo](controls/overlap-rail/demo.html) · [API](controls/overlap-rail/README.md) |
| Set Loom | Work with two independent sets of four symbolic loop labels. A real set operation produces the resulting interlaced loops on the loom, with duplicates removed. | [Demo](controls/set-loom/demo.html) · [API](controls/set-loom/README.md) |
| Sort Shelf | Choose a real sorting key and direction for four fixed fictional prop records. The parchment labels physically rearrange into stable computed order, including source-order tie handling. | [Demo](controls/sort-shelf/demo.html) · [API](controls/sort-shelf/README.md) |


### Folio H: eight verified live workshop mechanisms

| Control | Functional contract | Standalone preview |
|---|---|---|
| Matrix Slate | Edit six actual numeric cells in a two-by-three matrix, then transpose the displayed matrix into a three-by-two orientation. Each displayed cell remains mapped to the same canonical value. | [Demo](controls/matrix-slate/demo.html) · [API](controls/matrix-slate/README.md) |
| Union Spool | Combine three actual local intervals into their normalized continuous union. Original canvas strips display each range and a bottom track shows disjoint merged spans and total coverage. | [Demo](controls/union-spool/demo.html) · [API](controls/union-spool/README.md) |
| Index Drawer | Type a local lookup query and choose an actual suggested prop label. The archive card slides when selected; native text editing, arrow navigation, Enter, Escape and pointer choice share one selection model. | [Demo](controls/index-drawer/demo.html) · [API](controls/index-drawer/README.md) |
| Page Slicer | Navigate a fixed local twelve-item collection in actual page slices of three, four or six items. Changing page size keeps the old first item within the new page rather than jumping to the beginning. | [Demo](controls/page-slicer/demo.html) · [API](controls/page-slicer/README.md) |
| Radix Press | Convert a canonical bounded integer to binary, octal, decimal or hexadecimal and reverse-edit a valid numeral in the chosen radix. The paper receipt shows the real converted numeral. | [Demo](controls/radix-press/demo.html) · [API](controls/radix-press/README.md) |
| Draft Seal | Edit three local draft choices separately from the committed value. Apply transfers all changes atomically and lowers the brass seal; Cancel discards every uncommitted edit. | [Demo](controls/draft-seal/demo.html) · [API](controls/draft-seal/README.md) |
| Curve String | Adjust two cubic control ordinates and a local progress value. An actual plotted cubic curve changes shape, and the brass marker tracks the evaluated point on that curve. | [Demo](controls/curve-string/demo.html) · [API](controls/curve-string/README.md) |
| Date Span | Choose two actual local Gregorian dates and count inclusive calendar days and weekdays. Two separate calendar leaves present the boundaries and a brass marker moves by the resulting span. | [Demo](controls/date-span/demo.html) · [API](controls/date-span/README.md) |

## Gallery and standalone controls

Editorial workbench composition, not themed dashboard tiles. Each object can run without the gallery, one standalone JavaScript ES module with inline styles/template/raster layers, no runtime dependencies, external artwork requests, shared global event handlers or audio.

Serve authorized local candidate loopback:

    python3 -m http.server 8080 --bind 127.0.0.1

Open localhost:8080. One hundred and ten independent demo pages show companion instances and form reset. Browser with native custom elements, shadow DOM, ES modules and form-associated ElementInternals expected. The deployed workshop preview has passed the hosted browser gate.

## Integration

Load one module from its verified source path; host supplies the actual application state and business logic. Public properties, native interactions and composed change events are documented. Programmatic writes are silent except timer transition methods. Example local markup:

    <tw-puppet-salute id="puppet" name="salute"></tw-puppet-salute>
    <script type="module" src="./controls/puppet-salute/index.js"></script>

Embedded artwork requires no separate runtime image requests. Private source manifests do not establish registry availability; no installed public package claim. Candidate types exist but aren't independently compiled.

## Current verification

Static source checks passed: six standalone module syntax checks, exact embedded image comparisons, 17 distinct alpha WebP layers, private package inventory and source/demo/type paths.

[Hosted verification and Pages deployment](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52202988583) passed at commit `1581519101bd3b696eee2f516481f2b0d87615d7`: 36 independent control scenarios (6 controls × 3 viewport widths × 2 motion preferences), gallery rendering/overflow, asset decode, real native input and form interactions, and zero external requests/page errors. Deployment succeeded on attempt 2 after enabling GitHub Pages. All seven canonical routes in the published sitemap returned HTTP 200 with their expected canonical URLs. [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52202988549) passed; malware, dependency, code-scanning and secret-scanning lists had no open findings at the checkpoint. Local Chromium was unavailable; the browser evidence above is hosted, not a claimed local run. Type declarations have not been independently compiled.

For Folio B, root static verification covers eight distinct additional modules, 16 new original alpha WebP layers and 24 exact embedded references. [Folio B hosted verification and deployment](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52209245694) succeeded at commit `71828983d4ea2370785121005155b304514ecf6b`: 36 preserved first-batch and 48 Folio B native scenarios (84 total), actual gallery filter/reset, native controls, image decode, reduced motion and narrow widths. A terminal-addition Cue Ribbon focus defect was corrected using exact dataset comparison and a focused regression assertion; the fresh browser run passed. All 15 canonical production URLs returned HTTP 200. [Exact CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52209245731) passed, with zero open findings across all four security categories. The original six control and artwork files remain byte-for-byte unchanged. See [Folio B contracts](docs/folio-b/CONTRACTS.md), [art provenance](art/provenance-b.json), [Folio B testing](docs/folio-b/TESTING.md).

Folio C has eight locally verified original standalone modules, sixteen new original alpha WebP layers, eighteen matching embedded references, independent declarations and 48 successful hosted native scenarios. See [Folio C contracts](docs/folio-c/CONTRACTS.md), [art provenance](art/provenance-c.json), [Folio C testing](docs/folio-c/TESTING.md). The [Folio C Pages and hosted browser gate](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52212931034) passed at commit `a95e1ea9a2909aa4b07699aaf46870702c7f034e`: 36 first-batch, 48 Folio B and 48 Folio C native scenarios (132 total), gallery filtering/reset, real keyboard/pointer/touch, form, width and motion checks. All 23 canonical production pages were byte-verified, [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52212931110) passed with zero open alerts across all four security categories, and the new Counterweight Balance rendering was visually inspected. All 121 previous control and artwork blobs remained exact.

Folio D has eight locally verified new standalone native modules, sixteen original alpha image layers, 27 matching embedded references, private component manifests and 48 prepared independent hosted cases. See [Folio D contracts](docs/folio-d/CONTRACTS.md), [art provenance](art/provenance-d.json), [Folio D tests](docs/folio-d/TESTING.md). [Folio D hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52217830307) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52217830301) passed at exact source commit `666254ed359f2fc573b9af0dd2b328d2d9771184`. All 180 native scenarios across the four folios passed, including the new pegboard coordinate-alignment regression. Direct checks returned the exact deployed bytes for all 31 canonical pages, sitemap and robots; the refined pegboard module also matched its SHA-256.

This is an original source preview only. No public registry package, license grant or downloadable release is asserted. Further controls remain a roadmap rather than a completed count.

Folio E adds eight original native modules verified by strict local static checks, sixteen independent alpha WebPs and eighteen exact inline references. See [Folio E contracts](docs/folio-e/CONTRACTS.md), [art provenance](art/provenance-e.json) and [test plan](docs/folio-e/TESTING.md). Its 48 native browser scenarios, plus the 180 preserved previously hosted scenarios, make 228 verified hosted cases across 930/390/320 and normal/reduced motion. All 30 prior runtime, demo and artwork source bytes are unchanged. [Hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52223554935) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52223554944) passed at exact source commit `133985f033d24b69a97bd898d95b47a84c16281c`. All 228 native cases passed; an outdated gallery-reset assertion was corrected to assert the implemented count and independently check the verified-live label. Direct checks returned the exact bytes for 39 canonical routes, sitemap, robots and both catalogs (43 total). A live visual inspection confirmed Calendar Leaf correctly advanced February 28 to February 29 and March 1, 2028.

Folio F adds eight original native modules covered by strict local static checks, sixteen independent alpha WebPs and eighteen exact inline references. See [Folio F contracts](docs/folio-f/CONTRACTS.md), [art provenance](art/provenance-f.json) and [test plan](docs/folio-f/TESTING.md). Its 48 native browser cases alongside the 228 previously verified cases make 276 verified hosted scenarios across 930/390/320 and normal/reduced motion. All 38 prior runtime, demo and artwork source bytes remain unchanged. At exact source commit `9f3629018aa5709d92e9d6a35d6d7f85c4d5e8c7`, [hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52229323656) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52229323579) passed. GitHub job logs confirm 36 + 5 × 48 = 276 native cases, zero unexpected requests/page errors; the revised Fraction Wheel geometry tests ran for 0%, 25%, 50%, 75% and 100%. The direct public checks matched all 47 canonical routes plus sitemap, robots, both catalogs and the cache-versioned Fraction Wheel module (52 checks). A live visual inspection confirmed the proportionally filled circular sector, readable separate label, and reduction of 6/8 to 3/4 preserved a computed 270-degree gold sector and 75.0% readout.

Folio G adds eight original native modules with strict local static checks, sixteen independent alpha WebPs and twenty-three exact inline references. See [Folio G contracts](docs/folio-g/CONTRACTS.md), [art provenance](art/provenance-g.json) and [test plan](docs/folio-g/TESTING.md). Its 48 native browser cases alongside the 276 previously verified cases make 324 verified hosted scenarios across 930/390/320 and normal/reduced motion. The new geometry regressions inspect actual response-follower and overlap-region positions. All 46 prior runtime/demo/art source bytes remain unchanged; cache-versioned Pegboard Layout and Fraction Wheel URLs are preserved. At exact source commit `62fdfc34dc0d39fe5fd6b713e6e9adc3d4c7dbe0`, [hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52233093412) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52233093373) passed. Actual job logs record 36 + 6 × 48 = 324 native scenarios, zero unexpected requests/page errors. Direct checks returned exact bytes for 55 canonical routes, sitemap, robots and both catalogs (59 checks). A live visual inspection of Response Cam confirmed the same 50% input produced 50% under linear response and 25% under square response, with the brass follower moving to its actual derived position.

Folio H adds eight original native modules with strict local static checks, sixteen independent alpha WebPs and nineteen exact inline references. See [Folio H contracts](docs/folio-h/CONTRACTS.md), [art provenance](art/provenance-h.json) and [test plan](docs/folio-h/TESTING.md). Its 48 native browser scenarios plus the 324 previously verified make 372 verified actual hosted scenarios across 930/390/320 and normal/reduced motion. The new geometry regressions inspect actual merged interval width and cubic marker coordinates. All 54 prior runtime, demo and artwork source bytes remain exact, including cache-versioned Pegboard Layout and Fraction Wheel. At exact repaired source commit `215ed5985e66dd5da1de19e860a82071723fa0ad`, [hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52242341351) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52242341302) succeeded. Actual [browser job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52242341351/job/161554477646) logged 36 + 7 × 48 = 372 native scenarios across 930/390/320 and both motion preferences, zero unexpected external requests/page errors. Direct public checks matched 73 exact responses: 63 canonical routes, robots, sitemap, two catalogs and six repaired cache-versioned runtimes. Independent visual inspection verified the red cubic path visibly bends as first ordinate goes 30→100 and the brass bead follows its computed Y from 50 to 76.25; the companion remained 50. Radix Press’s visible receipt changed hexadecimal 2A→binary 101010 for decimal 42, with companion unchanged. Six genuine overlay stacking defects were repaired before live acceptance; the 54 prior controls and original artwork were preserved. No public package/release or reuse license granted.

## Rights and scope

New generated artwork is separately recorded and not reused from reference repos. No franchise likeness, soundtrack, outside texture, audio/music. Runtime packages private candidates pending review of code and artwork rights. Controls are local abstractions only, not actual stage machinery, physical safety measurements, payments, sensitive-data upload, weapons or external services.

[Next distinct controls](docs/ROADMAP.md) · [Accessibility](docs/ACCESSIBILITY.md) · [Notice](NOTICE.md) · [Security](SECURITY.md)

### Folio I: eight reconstructed verified live mechanisms

| Control | Actual local contract | Standalone |
|---|---|---|
| Priority Dispenser | At most six synthetic tickets with labels in a fixed local vocabulary, priorities 1–5 and immutable increasing IDs. An enqueue adds a ticket; highest priority is dequeued first, FIFO among equal priorities. Host assignment is normalized; form serializes queue and next ID. No external jobs. | [Demo](controls/priority-dispenser/demo.html) · [API](controls/priority-dispenser/README.md) |
| Run Ribbon | Source capped 64 Unicode code points. Runs are [single code point,count] pairs. Decoder accepts JSON array, positive counts and total <=64; invalid text retained as a draft without changing committed source. Lossless including spaces and emoji. | [Demo](controls/run-ribbon/demo.html) · [API](controls/run-ribbon/README.md) |
| Check Punch | First five ASCII digits use weights [1,3,1,3,1]. Expected check digit=(10−weighted sum mod 10) mod 10. Exactly six ASCII digits required. Educational model, not identity, authentication, banking, card or credential validation. | [Demo](controls/check-punch/demo.html) · [API](controls/check-punch/README.md) |
| Lap Spool | Elapsed milliseconds derived from performance.now, no wall-clock dependence. Starts with zero, pause snapshots, resume uses new monotonic epoch. Lap is an explicit cumulative snapshot; eight maximum. Reset stops. Form JSON local elapsedMs/laps/running. No scientific precision or actual timing claim. | [Demo](controls/lap-spool/demo.html) · [API](controls/lap-spool/README.md) |
| Segment Tray | Three integer parts 0–100; native edits cap the changed part at 100 minus others, host assignment clamps in array order; remainder 100−sum. Form value three parts, derived remainder readonly; no quantities of real materials. | [Demo](controls/segment-tray/demo.html) · [API](controls/segment-tray/README.md) |
| Angle Stage | Canonical angle integer 0–359. Circular hit surface converts actual pointer coordinates top=0, clockwise increasing, normalized to 0..359; center press does not change. Pointer capture supports drag; native range provides keyboard and touch alternative. No navigational guidance. | [Demo](controls/angle-stage/demo.html) · [API](controls/angle-stage/README.md) |
| Word Index | Text capped 180 Unicode code points; tokens are runs of letters, combining marks and numeric code points with optional interior apostrophe; lower-case NFC normalized, frequency desc with first-occurrence ties. Query capped32 code points; literal exact substring of the original text under case folding, not regex. No external lookup. | [Demo](controls/word-index/demo.html) · [API](controls/word-index/README.md) |
| Match Thread | Each sequence limited 16 Unicode code points. Exact code-point case-sensitive LCS dynamic programming. For ties, skip a left-string character first; result pairs preserve ascending indices. Form stores both strings only. No fuzzy inference/real-world matching. | [Demo](controls/match-thread/demo.html) · [API](controls/match-thread/README.md) |

Folio I uses a newly generated transparent original atlas. All sixteen crops reproduce exact atlas RGBA pixels and each standalone module embeds its own two layers. The previous lost candidate was not recoverable; this is a new independent reconstruction. Local static/model and hosted paint/hit, form, touch and keyboard checks passed. At exact reconstructed source commit `1e2fc0d6eac1c9b4a0ac5e6cde22112e79cd8a1e`, [Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52251550746) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52251550734) succeeded. Actual [browser job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52251550746/job/161583791191) logged 36 + 8 × 48 = 420 native scenarios across 930/390/320 and both motion settings, zero external requests/page errors. Direct public checks matched 83 exact resources (71 canonical routes, robots, sitemap, two catalogs and eight standalone I runtimes). Live Lap Spool advanced from zero to 16.29 seconds, recorded a 16.01-second cumulative lap, visibly rotated the separate brass needle and left the companion paused at zero. Angle Stage changed 45→180 degrees with the actual brass hand rotating; companion stayed 45. All four security alert lists showed zero open findings. The 70 controls are verified live; no license, package/release or independent TypeScript compiler pass asserted. See [Folio I design](docs/folio-i/DESIGN.md), [contracts](docs/folio-i/CONTRACTS.md), and [testing](docs/folio-i/TESTING.md). Registry releases remain zero.


### Folio J: eight verified live mechanisms

| Control | Actual local state | Demo |
|---|---|---|
| Cord Network | Toggle the six possible cords among four rehearsal pegs; real connected groups appear on the board and the brass shuttle follows the number of connected groups. | [Demo](controls/cord-network/demo.html) |
| Coin Counter | Set a fictional token amount and choose available denominations. The brass stack and numbered coin wells show the actual fewest-token exact solution, or no exact change. | [Demo](controls/coin-counter/demo.html) |
| Weekly Leaf | Select a local start weekday and recurring weekdays. Six actual next rehearsal offsets appear on the seven-slot calendar and the enamel marker moves to the first selected offset. | [Demo](controls/weekly-leaf/demo.html) |
| Permutation Rack | Choose an exact rank from 0–23 or increment it; the four physical ticket positions show the corresponding permutation, reconstructed without storing all possible orders. | [Demo](controls/permutation-rack/demo.html) |
| Domino Jig | Seat actual two-cell pieces on a four-by-four board. Overlap and outside placements are rejected; the ivory tile slides to the current candidate and valid placed tiles keep their exact two cells. | [Demo](controls/domino-jig/demo.html) |
| Automaton Gate | Enter a real sequence of A/B rehearsal cues. The puppet traverses the three-stage carved gate based on the deterministic automaton that recognizes the suffix ABA. | [Demo](controls/automaton-gate/demo.html) |
| Parcel Nest | Choose actual wooden parcel sizes and pack them into fixed ten-unit crates. Each parcel appears in its real first-fit crate, opening a new crate only when necessary. | [Demo](controls/parcel-nest/demo.html) |
| Gear Coupler | Set both tooth counts and handwheel position; a separate pair of brass gear images rotates in opposing directions and the actual ideal gear ratio and driven phase update. | [Demo](controls/gear-coupler/demo.html) |

[Folio J native contracts](docs/folio-j/CONTRACTS.md) · [Artwork provenance](art/provenance-j.json) · [Testing](docs/folio-j/TESTING.md). No package or release claim.

At the exact corrected source commit `577663f2cf1aaf195f34414ac0ac3c7baf603eb9`, [hosted Pages verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52267919722) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52267919786) passed. The [actual native Chrome job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52267919722/job/161637401292) logged 36 + 9 × 48 = 468 scenarios across three viewport widths and both motion preferences, zero unexpected external requests/page errors, including independent paint and endpoint checks. The corrected Cord Network cord endpoints now visibly enter the original brass holes; toggling A–C changed the first instance from two connected groups to one while the companion remained at two. Gear Coupler visibly rotated the paired gears from driver 90° to 359° and driven 300.0° to 120.7°, leaving the companion at its initial angles. All 91 checked public resources matched exact generated bytes (79 canonical routes, robots, sitemap, two catalogs and eight J modules); four actual security lists were empty. All prior artwork and other 77 runtime/demo controls were unchanged by the alignment repair. No new public package, licence or release claim.


### Folio K: eight verified live mechanisms

| Control | Actual local state | Demo |
|---|---|---|
| Bracket Nest | Enter a local symbolic bracket expression; an actual stack checks nesting and the brass clip seats at the first mismatch or end. | [Demo](controls/bracket-nest/demo.html) |
| Triangle Brace | Set three actual abstract side lengths. A triangle is constructed from their exact proportions only when the triangle inequality holds; a brass jaw tracks the apex. | [Demo](controls/triangle-brace/demo.html) |
| Stencil Fill | Toggle actual barriers and choose a seed on a four-by-four stencil. The paintbrush follows the seed and only reachable four-neighbor cells receive pigment. | [Demo](controls/stencil-fill/demo.html) |
| Pairing Shuttle | Permit or forbid actual pairings between three left and three right workshop labels. The shuttle traces a deterministic maximum one-to-one matching. | [Demo](controls/pairing-shuttle/demo.html) |
| Prefix Ledger | Edit five signed amounts and select an inclusive range. The actual cumulative totals and exact range sum appear in the original paper ledger, with the slider moving over the end column. | [Demo](controls/prefix-ledger/demo.html) |
| Remainder Wheel | Choose coefficient, remainder and modulus. The dark wood wheel marks every exact local solution of a·x ≡ b mod m; the brass pointer turns toward the first solution. | [Demo](controls/remainder-wheel/demo.html) |
| Search Caliper | Choose a lookup value; the sliding brass loupe follows the final insertion boundary of a real binary search over a fixed sorted collection, with the probe trace visible. | [Demo](controls/search-caliper/demo.html) |
| Kernel Press | Edit nine actual small values and choose a fixed three-by-three coefficient stencil. The brass press tracks the signed weighted sum, and the signed weighted sum is computed locally. | [Demo](controls/kernel-press/demo.html) |

[Folio K native contracts](docs/folio-k/CONTRACTS.md) · [Artwork provenance](art/provenance-k.json) · [Testing](docs/folio-k/TESTING.md). No package or release claim.

At exact corrected source commit `4a4bf439f9bc4e940f5845d8033500bfc2de3d36`, [hosted Pages verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52280597519) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52280597533) passed. The [actual native Chrome job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52280597519/job/161679676854) logged 36 + 10 × 48 = **516 passing native scenarios** across three viewport widths and both motion preferences, with zero unexpected external requests or page errors. All 99 directly checked public resources returned exact generated bytes (87 canonical routes, robots, sitemap, two catalogs and eight K modules). The initial Triangle Brace fixture sampled an unsettled CSS transition before immediately reversing it; the corrected test now waits for the invalid-state dock, requires movement in both directions and compares the brass caliper tip with the actual triangle apex. Live visual inspection confirmed that changing side C from 6 to 1 removes the invalid triangle and docks the jaw, while the companion maintains its area 20.333 and perimeter 21. Restoring side C to 6 returns the area 20.333 and aligns the jaw to the actual apex. Search Caliper changed from target 12 to 5, exact index 1 and probes 4, 2, 1, 0; the companion stayed at target 12/index 4, and the brass loupe visibly moved. The 24,542 independent Folio K model cases passed; all prior 78 runtime/demo/art paths remain exact. No public package, licensing or release claim.


### Folio L: eight verified live mechanisms

| Control | Actual local state | Demo |
|---|---|---|
| Carry Rack | Edit two whole local counts. The paper rack shows the real decimal addition columns and outgoing carries, with a brass pointer moving to the highest carried column. | [Demo](controls/carry-rack/demo.html) |
| Mirror Stencil | Edit a sixteen-cell pattern and choose its reflection axis. Actual mismatched pairs glow on the slate; mirror repair copies the canonical half of the board to its reflected counterpart. | [Demo](controls/mirror-stencil/demo.html) |
| Precedence Loom | Toggle actual before/after dependencies between four workshop labels. The directed threads produce a real deterministic topological ordering; unresolved nodes are identified if dependencies cycle. | [Demo](controls/precedence-loom/demo.html) |
| Huffman Tree | Set four local symbolic frequencies. The thread tree shows a deterministic minimum-weight merge; each actual prefix-free binary code and weighted code length updates. | [Demo](controls/huffman-tree/demo.html) |
| Affine Jig | Adjust two signed scales, shear and translation of an abstract unit square. The real transformed parallelogram and signed area are plotted, including collapsed and reflected shapes. | [Demo](controls/affine-jig/demo.html) |
| Quartile Press | Edit seven actual values. A real box-and-whisker plot gives minimum, lower quartile, median, upper quartile and maximum; the brass slider follows the median. | [Demo](controls/quartile-press/demo.html) |
| Latin Folio | Fill a local four-by-four Latin pattern. The proof stamp follows the first conflicting row; duplicate symbols in any row or column are identified, and a complete conflict-free square is recognized. | [Demo](controls/latin-folio/demo.html) |
| Cycle Spool | Write a numeric workshop tag into the rotating four-slot spool. Real bounded circular retention overwrites the oldest tag when full, and the winding arm points to the exact next slot. | [Demo](controls/cycle-spool/demo.html) |

[Folio L native contracts](docs/folio-l/CONTRACTS.md) · [Artwork provenance](art/provenance-l.json) · [Testing](docs/folio-l/TESTING.md). No package or release claim.

At exact source commit `29641be33bea86e13b25e06180c0877a99b397e8`, [hosted Pages verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52289819534) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52289819578) passed. The [actual native Chrome job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52289819534/job/161710329356) logged 36 + 11 × 48 = **564 passing native scenarios** across three viewport widths and both motion preferences, with zero unexpected external requests or page errors. All 107 directly checked public resources matched exact generated bytes (95 canonical routes, robots, sitemap, two catalogs and eight L modules). Live Carry Rack changed 178 + 256 = 434, carries 1, 1, 0, to 999 + 256 = 1255, carries 1, 1, 1; the brass pointer physically moved toward the hundreds column and the companion remained 434. Live Cycle Spool initially held 12, 34, 56 with next slot 4; writing 78 produced 12, 34, 56, 78 with next slot 1, and writing 90 produced retained order 34, 56, 78, 90 with next slot 2. The winding arm visibly pointed toward the next slot containing 34, while the companion remained 12, 34, 56 with next slot 4. All 18,218 independent Folio L model cases passed, and all prior 86 controls and artwork were preserved. No public package, licensing or release claim.


### Folio M: eight verified live mechanisms

| Control | Actual local state | Demo |
|---|---|---|
| Route Stage | Set local connection costs between five prop labels and select endpoints. The brass carriage moves along the route-length rail as the actual cheapest route is highlighted; separate cords register to the real graph nodes. | [Demo](controls/route-stage/demo.html) |
| Life Stencil | Edit a sixteen-cell stencil and advance one actual cellular generation. The separately painted dibber follows the first predicted birth (or first removal if no birth); each living cell is derived from the rule, not a visual preset. | [Demo](controls/life-stencil/demo.html) |
| Prime Plate | Set a bounded local integer limit and inspect one number. The plate marks actual primes and composites; the separate brass punch moves along a lower numeric inspection rail and reports the selected number’s smallest prime divisor. | [Demo](controls/prime-plate/demo.html) |
| Interleave Rail | Edit two bounded symbolic strings and an A/B pull pattern. Each pull consumes the next actual source character; the shuttle moves across the produced output and identifies an overrun. | [Demo](controls/interleave-rail/demo.html) |
| Best Span | Edit six signed local rehearsal scores. The actual highest-sum contiguous nonempty span is highlighted on the dark tray; a brass slider moves to that span’s midpoint. | [Demo](controls/best-span/demo.html) |
| Path Count Loom | Toggle obstacles in a four-by-four local board. Every cell displays the actually computed count of routes from the first square using only right and down moves; the brass tag follows the destination count. | [Demo](controls/path-count-loom/demo.html) |
| Scatter Frame | Edit four actual paired coordinates. The original frame plots each point at its true coordinate and the separate brass dot follows their computed centroid; the Pearson correlation is shown when defined. | [Demo](controls/scatter-frame/demo.html) |
| Elimination Carousel | Select a ring size and count step, then advance the circular rehearsal sequence. Actual counted-out labels disappear from the ring; the brass pointer identifies the next label and final remaining label. | [Demo](controls/elimination-carousel/demo.html) |

[Folio M native contracts](docs/folio-m/CONTRACTS.md) · [Artwork provenance](art/provenance-m.json) · [Testing](docs/folio-m/TESTING.md). No package or release claim.

At exact source commit `b5b3c36acf0e65f6e6c92d1b99b1b0d2e44c53e9`, [hosted native browser and Pages verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52308926186) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52308926263) passed. The [actual native verify job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52308926186/job/161774292337) and [deployment job](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52308926186/job/161777860040) both succeeded. All 115 directly checked public resources matched the generated bytes: 103 canonical routes, eight new standalone module URLs, gallery CSS, gallery JS, sitemap and robots. A separate unknown path returned HTTP 404. Live Route Stage changed the A–B cost from 2 to 9: the first instance rerouted from A → B → C → D → E at cost 6 (five labels) to A → C → D → E at cost 7 (four labels); the actual highlighted cords and physical carriage changed, while its companion remained at the initial route. Live Life Stencil advanced a three-cell horizontal pattern (row 2, columns 1–3) to the three-cell vertical pattern (column 2, rows 1–3) in generation 1, and back to horizontal in generation 2; the separate physical stencil reflected the state and its companion stayed at generation 0. All 137,748 independent Folio M model checks passed, including all finite four-by-four life masks and obstacle masks. The prior 94 controls and artwork remain exact. No public package, licensing or release claim.


### Folio N: eight newly implemented mechanisms; hosted verification pending

| Control | Actual local state | Demo |
|---|---|---|
| Layer Laminate | Adjust two actual glaze opacities and their stacking order. The ivory paper panel displays a true source-over composite, with the separate glass clip marking the front layer. | [Demo](controls/layer-laminate/demo.html) |
| Token Segmentation | Enter a bounded local label string and choose permitted dictionary tokens. The paper strip shows a real minimum-token segmentation when possible; the separate cutter aligns with the first actual break. | [Demo](controls/token-segmentation/demo.html) |
| Group Ledger | Edit four local material records and their signed units. The slate ledger computes actual counts and signed totals by category, with a brass marker moving to the most populated group. | [Demo](controls/group-ledger/demo.html) |
| Track Allocator | Set four actual rehearsal intervals. The green rail assigns each to the first available non-overlapping lane; the minimum number of lanes and true interval placement update. | [Demo](controls/track-allocator/demo.html) |
| Scene Choice | Rank three fictional stage scenes on five local rehearsal cards. The tally panel computes an actual transfer round and identifies the remaining chosen scene; the stamp moves to its column. | [Demo](controls/scene-choice/demo.html) |
| Dot Cell | Choose a basic uncontracted English Braille letter or edit six actual dot positions. The embossed paper cell shows the real Unicode pattern and its matching basic letter, with the separate punch following the highest active dot. | [Demo](controls/dot-cell/demo.html) |
| Determinant Slate | Edit nine actual small values. The slate computes an exact determinant and the three signed first-row cofactor terms; a brass clamp marks negative, zero or positive orientation. | [Demo](controls/determinant-slate/demo.html) |
| Complex Plane | Set two abstract complex numbers. Their true product is plotted as an actual vector on the wooden plane; the separate brass compass pointer turns toward its computed direction. | [Demo](controls/complex-plane/demo.html) |

[Folio N native contracts](docs/folio-n/CONTRACTS.md) · [Artwork provenance](art/provenance-n.json) · [Testing](docs/folio-n/TESTING.md). No package or release claim.
