# Curve String

Adjust two cubic control ordinates and a local progress value. An actual plotted cubic curve changes shape, and the brass marker tracks the evaluated point on that curve.

## Contract and negative paths

Integer ordinates and progress0–100. Cubic y=3(1-t)^2t*y1+3(1-t)t²*y2+100t³ (t normalized0..1); x controls 1/3,2/3 yield x≈t. Actual SVG path and marker coordinates with independent native sliders. JSON form object, abstract UI interpolation only.

## Example

    <tw-curve-string name="choice"></tw-curve-string>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
