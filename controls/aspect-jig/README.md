# Aspect Jig

Resize a real two-dimensional paper frame, with optional 2:1 aspect lock. The two dimensions remain independent when unlocked, and engaging the lock reconciles the pair.

## Contract and negative paths

Integer width10–100, height5–100, default locked2:1. Locked width rounds to even and height=width/2; native height edit derives width, programmatic locked object uses width as authority. Unlock retains values, relock reconciles from width. JSON form; toy paper geometry only.

## Example

    <tw-aspect-jig name="choice"></tw-aspect-jig>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/TESTING.md).
