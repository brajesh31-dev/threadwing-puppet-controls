# Verification evidence

## First public source-preview checkpoint

The first six original native controls passed static and hosted browser verification at commit `1581519101bd3b696eee2f516481f2b0d87615d7` on 28 December 2026. This is a development preview, not an assertion of a completed 219-control catalog.

- `python tests/static.py`: six module syntax checks, unique definitions, exact embedded original alpha WebP data matches, private manifests, source demo/type paths, no runtime imports or declared network/audio calls.
- `node tests/browser.mjs`: [hosted existing Chrome verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52202988583) passed 36 native standalone interaction scenarios (six controls × 930, 390 and 320 CSS pixels × standard/reduced motion), six gallery viewport/motion combinations, image decode, form/keyboard behavior, hold cancellation/confirmation, reorder, timer lifecycle, independent instances, overflow, and no external requests or page errors. Local wrapper was unavailable, so no local browser pass is claimed.
- The Pages deploy initially failed before the Pages source was enabled. After enabling Actions-backed Pages, the same verified deployment job succeeded on attempt 2.
- Seven canonical routes in the actual public sitemap (homepage plus six standalone control demos), robots.txt and sitemap.xml returned HTTP 200; each canonical page included its expected URL.
- [CodeQL analysis](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52202988549) passed. All four actual security lists (malware, Dependabot, code scanning, secret scanning) had zero open alerts at this checkpoint.

## Folio B verified evidence

Eight additional components pass a separate static suite: 16 new alpha WebP layers, 24 matching embedded references, eight independent runtime declarations and private manifests. Root gallery now includes a local search/filter/reset and both browser suites retain the original six-control tests, for 84 actual successful native control scenarios across three viewport widths and two motion modes. [Hosted run](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52209245694) passed at `71828983d4ea2370785121005155b304514ecf6b`, after a repaired final-addition focus bug in Cue Ribbon and an explicit regression assertion. All 15 canonical URLs returned HTTP 200; [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52209245731) passed and all four actual alert lists had no open findings. Authoring-only regeneration reproduced all eight runtime bytes exactly.

## Folio C verified evidence

Eight additional native modules passed syntax, strict source and embedded artwork checks; 16 independently hashed alpha WebPs and 18 matching inline asset references. 48 new native browser scenarios at 930,390,320 CSS pixels with both motion preferences passed in [Pages run 52212931034](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52212931034), alongside 84 preserved A and B scenarios (132 total). All 23 canonical production URLs were directly verified HTTP 200 with exact generated page bytes; [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52212931110) passed and all four actual security alert lists were clear.

## Folio D hosted and direct verification

Eight additional native standalone modules passed syntax, original art and embedded bytes checks, with 16 independent alpha WebPs and 27 matching inline assets. The 48 new native hosted scenarios plus 132 prior cases make 180 planned actual interactions, retaining 930/390/320 and both motion preferences. [Folio D hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52217830307) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52217830301) passed at exact source commit `666254ed359f2fc573b9af0dd2b328d2d9771184`. All 180 native scenarios across the four folios passed, including the new pegboard coordinate-alignment regression. Direct checks returned the exact deployed bytes for all 31 canonical pages, sitemap and robots; the refined pegboard module also matched its SHA-256.

## Folio E local and hosted verification

Eight additional source candidates pass strict local Node parsing, original atlas and layer hashes, private manifests and no runtime import/network/audio inspection. Sixteen new alpha WebP layers, eighteen verified inline references. Named isolated generator reproduces all eight runtime/declaration/manifest/demo/notice bytes and separate source art extraction reproduces all sixteen layer bytes. The thirty previously verified controls, their source demos and all prior artwork bytes remain exact. The local Pages generator builds 39 unique canonical routes from 38 source candidates and the root gallery.

The pinned workflow runs all five actual browser harnesses: 36 Folio A cases + 4 × 48 Folio B–E cases = 228 verified native browser scenarios across 930/390/320 CSS pixels and normal/reduced motion. Folio E includes leap date arithmetic, midnight rollover, real XY pointer capture and sliders, native mixed checkboxes, color calculation, exact line wrapping, literal proof commits and branch collapse/focus behavior. This local environment has no functioning Chromium executable; hosted Chrome supplied the browser verification. [Hosted Pages and native browser verification](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52223554935) and [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52223554944) passed at exact source commit `133985f033d24b69a97bd898d95b47a84c16281c`. All 228 native cases passed; an outdated gallery-reset assertion was corrected to assert the implemented count and independently check the verified-live label. Direct checks returned the exact bytes for 39 canonical routes, sitemap, robots and both catalogs (43 total). A live visual inspection confirmed Calendar Leaf correctly advanced February 28 to February 29 and March 1, 2028. TypeScript compilation is not claimed. See [Folio E evidence](folio-e/TESTING.md).

## What this does not prove

The 219-control target is not yet fulfilled. No public package, release or independent type compilation is claimed. No licensing permission is granted by publication of the preview. Each future control needs its own contract checks, original artwork provenance and actual hosted browser verification before expanding the live count.

## Reproduce

Run each of tests/static.py and tests/static-b.py through tests/static-e.py, and Node syntax checking each corresponding browser harness. For isolated Folio E source regeneration, use tools/build-folio-e.py --output NEW_DIRECTORY and tools/extract-folio-e.py --output ANOTHER_NEW_DIRECTORY. Never overwrite the integrated source. The browser harness requires an existing compatible Chrome or Chromium executable and a test-only Playwright install; use `CHROMIUM_PATH` to select that executable. It uses a local loopback server, synthetic controls and local state only. Never insert private values into fixtures or enable audio. See the pinned Pages workflow for the hosted setup.
