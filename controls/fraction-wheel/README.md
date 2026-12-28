# Fraction Wheel

Edit a genuine fraction and simplify it using its greatest common divisor. A carved dial fills the actual proportion, and reducing the pair preserves that proportion exactly.

## Contract and negative paths

Proper integer fraction denominator1–12, numerator0–denominator. Denominator reduction clamps numerator; readonly reduced pair computed using Euclidean gcd, zero reduces to0/1. Reduce action preserves ratio. The gold sector is an exact n/d sweep (0–360 degrees) centered over the original carved dial; the small brass orbit marker points to the sector boundary and the separate readout displays fraction and percent. Zero has no gold area, full has no unfilled area. JSON form tuple.

## Example

    <tw-fraction-wheel name="choice"></tw-fraction-wheel>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
