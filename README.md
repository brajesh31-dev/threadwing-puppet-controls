# Threadwing Puppet Controls

Small actions, physical consequences. An original native control library staged in a hand-worked marionette workshop. Carved beech, pinned brass joints, woven cords, fabric and painted scenery make the **moving object itself** the interface. Not a static card library; six objects carry six different local state contracts.

**Roadmap target: 219. Implemented and verified live: 6. Registry releases/packages: 0.** The target was selected once. The first six are a quality-gated foundation, not a claim that the target is already built.

[Live workshop preview](https://brajesh31-dev.github.io/threadwing-puppet-controls/) · [Source gallery](index.html) · [Design](docs/DESIGN.md) · [Native API](docs/API.md) · [Motion](docs/MOTION.md) · [Test evidence](docs/TESTING.md) · [Artwork provenance](art/provenance.json)

## Explore the mechanisms

The workshop objects derive from an original transparent image-generated sprite atlas. Seventeen transparent WebP source layers were cropped and converted without external images or reused franchise content. Separate object layers move to make state legible. Unlike a screenshot, the arm lifts only as the switch changes, the weight shifts height when the range changes, and a reordered prop has a different real serializable position.

| Control | Actual functional model | Moving object | Standalone |
|---|---|---|---|
| Puppet Salute | Boolean switch, form value, reflected checked state | pinned arm rises, crossbar twists and connected cord shortens | [Demo](controls/puppet-salute/demo.html), [API](controls/puppet-salute/README.md) |
| Thread Tension | 0–100 integer range, native intermediate/commit events | wheel/spool rotate, rope and weight follow value | [Demo](controls/thread-tension/demo.html), [API](controls/thread-tension/README.md) |
| Scene Cradle | mutually exclusive bird, moon or mask with roving keyboard focus | scenery carriage slides under drapes | [Demo](controls/scene-cradle/demo.html), [API](controls/scene-cradle/README.md) |
| Cue Clamp | 850 ms deliberate hold, early release/move-away/Escape/blur/disconnect cancellation and reversal | cord/tassel retract and clamp settles | [Demo](controls/cue-clamp/demo.html), [API](controls/cue-clamp/README.md) |
| Prop Rail | four unique props, actual reordered cloned arrays and focus | real DOM order with FLIP animation | [Demo](controls/prop-rail/demo.html), [API](controls/prop-rail/README.md) |
| Curtain Wind Timer | monotonic local duration/start/pause/resume/reset and completion | winding spool and curtains follow actual elapsed | [Demo](controls/curtain-wind-timer/demo.html), [API](controls/curtain-wind-timer/README.md) |

## Gallery and standalone controls

Editorial workbench composition, not themed dashboard tiles. Each object can run without the gallery, one standalone JavaScript ES module with inline styles/template/raster layers, no runtime dependencies, external artwork requests, shared global event handlers or audio.

Serve authorized local candidate loopback:

    python3 -m http.server 8080 --bind 127.0.0.1

Open localhost:8080. Six independent demo pages show companion instances and form reset. Browser with native custom elements, shadow DOM, ES modules and form-associated ElementInternals expected. The deployed workshop preview has passed the hosted browser gate.

## Integration

Load one module from its verified source path; host supplies the actual application state and business logic. Public properties, native interactions and composed change events are documented. Programmatic writes are silent except timer transition methods. Example local markup:

    <tw-puppet-salute id="puppet" name="salute"></tw-puppet-salute>
    <script type="module" src="./controls/puppet-salute/index.js"></script>

Embedded artwork requires no separate runtime image requests. Private source manifests do not establish registry availability; no installed public package claim. Candidate types exist but aren't independently compiled.

## Current verification

Static source checks passed: six standalone module syntax checks, exact embedded image comparisons, 17 distinct alpha WebP layers, private package inventory and source/demo/type paths.

[Hosted verification and Pages deployment](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52202988583) passed at commit `1581519101bd3b696eee2f516481f2b0d87615d7`: 36 independent control scenarios (6 controls × 3 viewport widths × 2 motion preferences), gallery rendering/overflow, asset decode, real native input and form interactions, and zero external requests/page errors. Deployment succeeded on attempt 2 after enabling GitHub Pages. All seven canonical routes in the published sitemap returned HTTP 200 with their expected canonical URLs. [CodeQL](https://github.com/brajesh31-dev/threadwing-puppet-controls/actions/runs/52202988549) passed; malware, dependency, code-scanning and secret-scanning lists had no open findings at the checkpoint. Local Chromium was unavailable; the browser evidence above is hosted, not a claimed local run. Type declarations have not been independently compiled.

This is an original source preview only. No public registry package, license grant or downloadable release is asserted. Further controls remain a roadmap rather than a completed count.

## Rights and scope

New generated artwork is separately recorded and not reused from reference repos. No franchise likeness, soundtrack, outside texture, audio/music. Runtime packages private candidates pending review of code and artwork rights. Controls are local abstractions only, not actual stage machinery, physical safety measurements, payments, sensitive-data upload, weapons or external services.

[Next distinct controls](docs/ROADMAP.md) · [Accessibility](docs/ACCESSIBILITY.md) · [Notice](NOTICE.md) · [Security](SECURITY.md)
