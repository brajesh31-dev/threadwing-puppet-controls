# Source preview embedding

Load one module from a local HTTP origin. The runtime has no external imports, requests or dependencies. It requires modern Custom Elements, Shadow DOM, ElementInternals and structuredClone. Manifests are private and reserved solely as source-preview contracts; no publication claim.

    <script type="module" src="controls/unit-gauge/index.js"></script>
    <form>
      <tw-unit-gauge name="length"></tw-unit-gauge>
      <button type="reset">Restore initial</button>
    </form>

Set value via the documented property, not by manipulating shadow nodes. Read detail from the named element's threadwing-change event. An object or array received in the event is a cloned snapshot. For the unit gauge, always use canonical mm rather than round-tripping through a formatted display string. For workshop sort, use both group and item in one property update.

For Label Proof, use checkValidity on the enclosing form before any local form processing; FormData alone does not perform validation. This is a synthetic format check, not an actual secret or identity check. The demo intentionally starts invalid; choose the safe sample independently in each companion before the whole form becomes valid. The demo has no actual form submit or network operations. For Shortcut Key, do not route emitted labels to system shortcuts or external commands. This is only a local editor.

Use the fixed names in Hanging Priority to render the order elsewhere; it always has all four. For Branch Gate use external property writes only for restoring known safe local state; the accessible native actions enforce the guarded transition. The step is not real-world approval.
