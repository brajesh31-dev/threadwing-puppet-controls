# Script Scroll

Edit a bounded fictional cue note. A parchment card physically unrolls as the actual local text grows; text length, preview and value remain native.

## Contract and negative paths

Bounded string value and limit integer 1–200. Raw host input limited to 2048 UTF-16 units before segmentation; Intl.Segmenter grapheme fallback Array.from code points, not guaranteed graphemes. Native textarea input emits threadwing-input; commit or Clear emits threadwing-change {value,previous,count,limit}. Programmatic writes silent, form value local text; no files/network messages. Reset initial normalized value.

## Example

    <tw-script-scroll name="script" value="Quiet rehearsal" limit="120"></tw-script-scroll>

Use one standalone module, requires native Custom Elements/Shadow DOM (ElementInternals for form controls). Original inline WebP art; no imports or runtime asset requests. Programmatically set documented public values, not private shadow nodes. Native controls expose labels/status, reduced motion removes nonessential transitions. No actual services, messages, money, external data or sound. Source-preview candidate only; browser verification described in [test evidence](../../docs/folio-b/TESTING.md).
