# Joint Window

Select a noncrossing interval by moving two brass stop markers. Both actual values govern the open length between independent stage joints.

## Contract and negative paths

Value pair [low,high] normalized 0–100 sorted, fresh array; low/high setters clamp to peer. Native range input updates each endpoint, threadwing-input for intermediate, threadwing-change on commit with {value,previous,endpoint,span}. Programmatic writes silent; form JSON pair; reset initial. No real positioning/navigation.

## Example

    <tw-joint-window name="window" low="20" high="80"></tw-joint-window>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-b/TESTING.md).
