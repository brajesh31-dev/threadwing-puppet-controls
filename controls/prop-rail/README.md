# Prop Rail

Order theatrical props on a carved rail. Each piece moves to its real position; adjacent action buttons update a serializable order, preserving focus.

## Use

<code>import './index.js';</code>

```html
<tw-prop-rail name="props"></tw-prop-rail>
```

## Native contract

Array value [bird,moon,mask,lantern] in unique order. Adjacent moves via buttons or Alt+arrow on selected item; reset restores canonical ordering. Independent cloned event detail arrays and form JSON string. Invalid input normalizes to default.

Public tag: **tw-prop-rail**. The single module embeds original authored raster layers. No assets requested, no network dependencies. Decorative imagery uses blank alt and native named controls. Human-readable status independent of color and motion; CSS honors reduced-motion. No real service, payment, external action, physical measurement or sound.

## Checks

See [browser scenarios](../../tests/browser.mjs) for actual interaction, cancellation, independent instances and form values. The gallery is a local candidate, not a published package or live deployment.
