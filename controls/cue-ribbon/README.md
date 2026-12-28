# Cue Ribbon

Build a short unique fictional cue sequence. Actual ribbon cards drop onto brass pegs as list entries are added; remove or undo individual edits.

## Contract and negative paths

Ordered unique list reveal/salute/shift/dim, at most four, add via select, remove and clear, capped 30 accepted snapshots for Undo; programmatic value clears history. User event {value,previous,action,id}, clones both arrays; form JSON. Empty/full/duplicate controls disabled, remove/undo focus recovery.

## Example

    <tw-cue-ribbon name="ribbon" value="reveal"></tw-cue-ribbon>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-b/TESTING.md).
