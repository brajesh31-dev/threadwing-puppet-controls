# Page Slicer

Navigate a fixed local twelve-item collection in actual page slices of three, four or six items. Changing page size keeps the old first item within the new page rather than jumping to the beginning.

## Contract and negative paths

Page size3/4/6, page clamped1..12/size; native resize maps old first item index into new page, actual collection slice. Readonly fresh items array, JSON form configuration. Fixed synthetic labels, no external fetch.

## Example

    <tw-page-slicer name="choice"></tw-page-slicer>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
