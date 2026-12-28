# Pegboard Layout

Fill or clear real cells in a tiny 3×3 workshop board. Each carved peg seats in its actual coordinate; the grid enforces a four-peg capacity.

## Contract and negative paths

Sorted unique coordinate set A1–C3, maximum four; invalid keys ignored. Native checkboxes enforce capacity; diagonal assigns exact pattern, clear empties. JSON form list, no actual occupancy/reservation.

## Example

    <tw-pegboard-layout name="choice"></tw-pegboard-layout>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-d/TESTING.md).
