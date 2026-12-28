# Call Clock

Set a local time-of-day label (not a timer). Two brass hands point at actual hour and minute values and carry correctly through a day boundary.

## Contract and negative paths

24-hour HH:mm, invalid defaults09:30. Native time input or five-minute wraps across midnight, no real clock, scheduling or timer. Clock hand angles derived from hour+minute, form HH:mm string.

## Example

    <tw-call-clock name="choice"></tw-call-clock>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
