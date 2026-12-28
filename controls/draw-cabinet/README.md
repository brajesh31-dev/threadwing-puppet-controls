# Draw Cabinet

Draw each of four fictional cue labels exactly once in a reproducible seeded order. The dispenser ejects the actual next label and retains a finite exhausted state.

## Contract and negative paths

Seed integer0–99 and cursor0–4. Deterministic permutation using small seeded Fisher-Yates arithmetic (not cryptography), drawn getter fresh ordered prefix. Seed edit resets cursor; fourth draw exhausts. Restart same seed, same order. No gambling, payments or rewards. JSON form.

## Example

    <tw-draw-cabinet name="choice"></tw-draw-cabinet>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
