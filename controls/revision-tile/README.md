# Revision Tile

Record reversible changes to an ornamental surface motif. The actual undo/redo cursor traverses a bounded history; a fresh edit after undo discards the future.

## Contract and negative paths

Three allowed motifs; bounded independent history of20. Commit distinct value, undo/redo move cursor, later commit truncates forward revisions. Silent programmatic value/reset reinitializes revision history. Form current motif; local decoration only.

## Example

    <tw-revision-tile name="choice"></tw-revision-tile>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-c/TESTING.md).
