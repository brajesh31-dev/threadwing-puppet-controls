# Source preview embedding

Use a local HTTP server and load exactly the chosen module. No required runtime imports, requests or external assets. Modern Custom Elements, Shadow DOM, ElementInternals and structuredClone are required.

    <script type="module" src="controls/stage-coordinate/index.js"></script>
    <form>
      <tw-stage-coordinate name="point"></tw-stage-coordinate>
      <button type="reset">Restore initial point</button>
    </form>

Use documented properties rather than manipulating shadow nodes. For Stage Coordinate set value to an x/y pair; never send it to real geographic or machinery services. For pigment blend, keep the two integer amounts as the authoritative form value and use the readonly color for local preview. The digital interpolation has no real material calibration.

For Line Compositor, use the readonly fresh lines array if the host needs the computed preview. The form stores content and width, not a file. For Literal Proof, matches and preview are readonly computed properties, and actual source changes only on accepted Commit replacement or explicit host/native text edit. Do not pass untrusted event text to an HTML parser or external command. Use textContent.

For Outline Rack, use a single object containing expanded groups and selected path. Native group buttons toggle visible lists and selected leaf labels identify the current path. Expansion never confers access to secret data. Date/time labels are synthetic, local strings and not real schedule records. All private manifests are source-preview aids only; no package availability or redistribution claim.
