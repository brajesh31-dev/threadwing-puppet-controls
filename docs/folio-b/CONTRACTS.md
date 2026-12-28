# Genuine native public contracts

Each module registers one unique custom-element tag. All event details describe local state (not permission to send a real service action); events bubble and are composed. Host-owned programmatic assignments are silent; user actions emit only on defined successful transitions except filter events documenting filter changes. Modern Custom Elements, Shadow DOM, ElementInternals where form association applies.

| Tag | State | Event |
|---|---|---|
| tw-bobbin-stepper | integer value 0–12, disabled | threadwing-change value, previous, action wind/remove/reset |
| tw-joint-window | low/high or pair value, noncrossing 0–100, disabled | threadwing-input and threadwing-change with value/previous pair, endpoint, span |
| tw-pose-rack | unique array max2 of bow/wide/seated, unavailable array, disabled | threadwing-change cloned value/previous |
| tw-stage-hatch | open/value boolean, disabled | threadwing-change value/previous |
| tw-cue-ribbon | ordered unique array of reveal/salute/shift/dim, disabled | threadwing-change value/previous/action/id |
| tw-mask-archive | value grove/ember/twilight or empty, query80, tone, readonly matches, disabled | threadwing-change selection; threadwing-filter with query/tone/matches |
| tw-cord-ledger | value left, total 1–24, readonly right, disabled | threadwing-change value/right/total/previous/action |
| tw-script-scroll | bounded string value, limit1–200, disabled | threadwing-input and threadwing-change value/previous/count/limit |

## State constraints

- Bobbin bounds count; invalid finite values round/clamp, invalid number defaults3; native controls disabled at boundaries. Reset count zero; form reset original initial.
- Joint Window individual endpoints clamp against peer; whole pair sorts with finite rounded bounds, input detail for intermediate changes, change on actual native commit. Form JSON pair. Programmatic array reads cloned.
- Pose Rack accepts distinct available choices up to two; programmatic unavailable removes hidden choice; unselected disabled when cap reached, selected remains operable. Form JSON.
- Stage Hatch exposes real content hidden state, aria-expanded; collapse focus returns to labeled toggle if focus inside slotted content. Not a lock or authorization barrier. Disclosure intentionally not form-associated.
- Cue Ribbon unique options, no duplicate additions, history clones prior accepted arrays (max30); removing actual cue and undo restores prior sequence. Programmatic value resets local history. Form JSON.
- Mask Archive query/tone intersects fixed original objects; filtering does not silently deselect. Hidden selection status explicit; empty selection omitted from form. No real archive or personal record.
- Cord Ledger transfers one between two bins, total conserved; value plus right equals total, programmatic total bounds/clamps. Reset split floor left; form reset initial pair. Form JSON object.
- Script Scroll raw host text capped before segmentation at 2048 UTF-16 units; Intl.Segmenter grapheme behavior when available, Array.from code-point fallback otherwise. Public limit 1–200 rounded/bounded. Text inserted literally via textContent (no HTML execution), native textarea input/commit; Clear emits change. Form local text, no file/export/messages.

Source preview only. All property/event declaration files are draft declarations, not independently compiled or published. Detailed per-control [catalog](../../catalog-expansion-b.json) and README contracts.
