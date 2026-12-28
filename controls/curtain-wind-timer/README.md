# Curtain Wind Timer

A local timed cue where the velvet curtains gradually close as elapsed time changes and the brass winding spool follows it. Start, pause, resume and reset without sound.

## Use

<code>import './index.js';</code>

```html
<tw-curtain-wind-timer name="timer" duration="15"></tw-curtain-wind-timer>
```

## Native contract

Integer duration 5–60 sec, elapsed readonly ms, running readonly, start/pause/reset explicit methods emit action events. Completion emits finish once; disconnect/disable silently freeze; no autoplay/sound. Form value elapsed whole seconds.

Public tag: **tw-curtain-wind-timer**. The single module embeds original authored raster layers. No assets requested, no network dependencies. Decorative imagery uses blank alt and native named controls. Human-readable status independent of color and motion; CSS honors reduced-motion. No real service, payment, external action, physical measurement or sound.

## Checks

See [browser scenarios](../../tests/browser.mjs) for actual interaction, cancellation, independent instances and form values. The gallery is a local candidate, not a published package or live deployment.
