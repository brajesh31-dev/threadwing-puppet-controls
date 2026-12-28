# Threadwing Puppet Controls

Small actions, physical consequences. An original native control library staged in a hand-worked marionette workshop. Carved beech, pinned brass joints, woven cords, fabric and painted scenery make the **moving object itself** the interface. Not a static card library; six objects carry six different local state contracts.

**Candidate target: 219. Implemented locally: 6. Verified live: 0. Registry releases/packages: 0.** The target was selected once. The first six are a quality-gated foundation, not a claim that the target is already built.

[Local gallery](index.html) · [Design](docs/DESIGN.md) · [Native API](docs/API.md) · [Motion](docs/MOTION.md) · [Test evidence](docs/TESTING.md) · [Artwork provenance](art/provenance.json)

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

Open localhost:8080. Six independent demo pages show companion instances and form reset. Browser with native custom elements, shadow DOM, ES modules and form-associated ElementInternals expected. Actual browser verification pending.

## Integration

Load one module from its verified source path; host supplies the actual application state and business logic. Public properties, native interactions and composed change events are documented. Programmatic writes are silent except timer transition methods. Example local markup:

    <tw-puppet-salute id="puppet" name="salute"></tw-puppet-salute>
    <script type="module" src="./controls/puppet-salute/index.js"></script>

Embedded artwork requires no separate runtime image requests. Private source manifests do not establish registry availability; no installed public package claim. Candidate types exist but aren't independently compiled.

## Current verification

Static evidence: six standalone module syntax checks, exact embedded image matches, 17 distinct alpha WebP layers and private package inventory verified. Browser regression scenarios written for all six across 1200,390,320 CSS widths, normal/reduced motion, keyboard/pointer actions, forms and independent instances, **not run**. Installed Chromium wrapper couldn't locate executable; no cached Playwright browser. No downloader workaround or fabricated screenshots. Root reviewer should run actual suite and inspect visual alignment before publication or quality comparison claims.

## Rights and scope

New generated artwork is separately recorded and not reused from reference repos. No franchise likeness, soundtrack, outside texture, audio/music. Runtime packages private candidates pending review of code and artwork rights. Controls are local abstractions only, not actual stage machinery, physical safety measurements, payments, sensitive-data upload, weapons or external services.

[Next distinct controls](docs/ROADMAP.md) · [Accessibility](docs/ACCESSIBILITY.md) · [Notice](NOTICE.md) · [Security](SECURITY.md)
