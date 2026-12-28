# Radix Press

Convert a canonical bounded integer to binary, octal, decimal or hexadecimal and reverse-edit a valid numeral in the chosen radix. The paper receipt shows the real converted numeral.

## Contract and negative paths

Canonical integer0–4095, radix2/8/10/16, readonly uppercase numeral. Decimal edit clamps, radix changes representation only. Reverse numeral native change validates all digits in radix, range≤4095; invalid draft is retained with aria-invalid and does not change form value or emit change. Subsequent valid edit or programmatic/reset clears draft error. JSON committed number/radix.

## Example

    <tw-radix-press name="choice"></tw-radix-press>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
