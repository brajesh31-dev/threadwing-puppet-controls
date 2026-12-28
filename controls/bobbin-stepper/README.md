# Bobbin Stepper

Step a bounded count of decorative coils; a real stack grows around a carved bobbin, with separate increment and decrement controls.

## Contract and negative paths

Integer value 0–12 (round/clamp; invalid defaults to 3), disabled, threadwing-change {value,previous,action: wind|remove|reset}. Programmatic/initial writes silent; user step updates count and rendered ring nodes, Reset zero, form reset first connected initial. Buttons native keyboard/touch; disabled boundaries. Actual output is local count, not physical machinery.

## Example

    <tw-bobbin-stepper name="bobbin" value="3"></tw-bobbin-stepper>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-b/TESTING.md).
