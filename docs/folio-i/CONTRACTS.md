# Folio I — native API contracts

All eight custom elements are one standalone JavaScript file each. Shadow DOM encapsulates internals. A documented `value` object is cloned on assignment and read; `disabled` and native disabled fieldset exclude form values. The optional `label` slot is purely a label customization. A JSON value serializes through ElementInternals; form reset restores initial state without emitting a change. Standard native input/change and bubbling, composed `threadwing-change` accompany user state changes only, with cloned old/current values and action. No runtime dependencies or network APIs.

## Priority Dispenser

At most six synthetic tickets with labels in a fixed local vocabulary, priorities 1–5 and immutable increasing IDs. An enqueue adds a ticket; highest priority is dequeued first, FIFO among equal priorities. Host assignment is normalized; form serializes queue and next ID. No external jobs.

[Standalone module](../../controls/priority-dispenser/index.js) · [API and initial state](../../controls/priority-dispenser/README.md) · [Type declaration](../../controls/priority-dispenser/index.d.ts).

## Run Ribbon

Source capped 64 Unicode code points. Runs are [single code point,count] pairs. Decoder accepts JSON array, positive counts and total <=64; invalid text retained as a draft without changing committed source. Lossless including spaces and emoji.

[Standalone module](../../controls/run-ribbon/index.js) · [API and initial state](../../controls/run-ribbon/README.md) · [Type declaration](../../controls/run-ribbon/index.d.ts).

## Check Punch

First five ASCII digits use weights [1,3,1,3,1]. Expected check digit=(10−weighted sum mod 10) mod 10. Exactly six ASCII digits required. Educational model, not identity, authentication, banking, card or credential validation.

[Standalone module](../../controls/check-punch/index.js) · [API and initial state](../../controls/check-punch/README.md) · [Type declaration](../../controls/check-punch/index.d.ts).

## Lap Spool

Elapsed milliseconds derived from performance.now, no wall-clock dependence. Starts with zero, pause snapshots, resume uses new monotonic epoch. Lap is an explicit cumulative snapshot; eight maximum. Reset stops. Form JSON local elapsedMs/laps/running. No scientific precision or actual timing claim.

[Standalone module](../../controls/lap-spool/index.js) · [API and initial state](../../controls/lap-spool/README.md) · [Type declaration](../../controls/lap-spool/index.d.ts).

## Segment Tray

Three integer parts 0–100; native edits cap the changed part at 100 minus others, host assignment clamps in array order; remainder 100−sum. Form value three parts, derived remainder readonly; no quantities of real materials.

[Standalone module](../../controls/segment-tray/index.js) · [API and initial state](../../controls/segment-tray/README.md) · [Type declaration](../../controls/segment-tray/index.d.ts).

## Angle Stage

Canonical angle integer 0–359. Circular hit surface converts actual pointer coordinates top=0, clockwise increasing, normalized to 0..359; center press does not change. Pointer capture supports drag; native range provides keyboard and touch alternative. No navigational guidance.

[Standalone module](../../controls/angle-stage/index.js) · [API and initial state](../../controls/angle-stage/README.md) · [Type declaration](../../controls/angle-stage/index.d.ts).

## Word Index

Text capped 180 Unicode code points; tokens are runs of letters, combining marks and numeric code points with optional interior apostrophe; lower-case NFC normalized, frequency desc with first-occurrence ties. Query capped32 code points; literal exact substring of the original text under case folding, not regex. No external lookup.

[Standalone module](../../controls/word-index/index.js) · [API and initial state](../../controls/word-index/README.md) · [Type declaration](../../controls/word-index/index.d.ts).

## Match Thread

Each sequence limited 16 Unicode code points. Exact code-point case-sensitive LCS dynamic programming. For ties, skip a left-string character first; result pairs preserve ascending indices. Form stores both strings only. No fuzzy inference/real-world matching.

[Standalone module](../../controls/match-thread/index.js) · [API and initial state](../../controls/match-thread/README.md) · [Type declaration](../../controls/match-thread/index.d.ts).

