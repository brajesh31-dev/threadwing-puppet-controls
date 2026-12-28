# Hysteresis Gate

Move an abstract local signal through two separate thresholds. The brass latch remembers its previous state inside the intervening band, then opens or closes at the corresponding boundary.

## Contract and negative paths

Signal0–100, low0–99, high clamped to low+1..100. Open at signal≥high, closed at signal≤low, retain supplied previous open state inside band. Native edits merge prior state, form JSON object; programmatic state inside band can explicitly select memory. Abstract local UI, no actual machine.

## Example

    <tw-hysteresis-gate name="choice"></tw-hysteresis-gate>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
