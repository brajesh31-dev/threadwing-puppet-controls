# Evidence and verification

Run python tests/static-c.py after regenerating source. This checks exact target/prior/local counts, unique tags disjoint from all fourteen prior controls, artwork reference SHA-256, original layer hashes and alpha evidence, private manifest and runtime-only export path, Node parsing and absence of import or network/audio runtime calls. It is not an accessibility, browser or TypeScript compile certification.

The Playwright runner tests eight independent actual components at viewport widths 930/390/320 in normal and reduced motion: 48 component scenarios, six gallery profiles. It checks native keyboard and touch interactions, independent companion state, real form serialization/reset/disabled omission, boundary behavior, event payload and actual rendered state. It checks local-only requests, page errors and horizontal overflow. Hosted testing must execute this runner with Playwright and a working Chromium. No browser installation attempts or bypass of missing local runtime are part of this task.

Local status: Node syntax/static and link evidence can be reproduced; the native browser scenarios are written but not executed on this computer. Actual published pages and accessibility technology review are pending. No synthetic pass is substituted.
