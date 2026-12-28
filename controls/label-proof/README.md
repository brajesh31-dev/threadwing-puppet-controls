# Label Proof

Validate a short synthetic label code. The paper tag receives an ink mark only when the current value conforms to the exact local format; invalid values fail native form constraint validation.

## Contract and negative paths

String capped at 12 UTF-16 units. Valid iff uppercase ASCII two letters + hyphen + three digits, not a credential. Invalid form constraint via ElementInternals, form value still raw bounded text (FormData construction alone does not validate). No markup injection: literal textContent. Native input events commit as edits. Disabled clears validation constraint.

## Example

    <tw-label-proof name="choice"></tw-label-proof>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-d/TESTING.md).
