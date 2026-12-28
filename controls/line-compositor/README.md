# Line Compositor

Compose a bounded local string into actual lines at a chosen column width. Brass spacers move as the line measure changes and paper preview renders the exact wrapped line output.

## Contract and negative paths

Bounded text180 UTF-16 units and integer width8–32. Explicit newline segments preserved; spaces normalized between words; long words split by Unicode code point, not full graphemes. Readonly fresh lines array. JSON form object, actual literal text preview, no exports.

## Example

    <tw-line-compositor name="choice"></tw-line-compositor>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
