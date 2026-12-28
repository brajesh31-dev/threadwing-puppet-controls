# Folio J · source integration

Use the local component file as a native module; no framework or registry is required. Example:

```html
<script type="module" src="./controls/cord-network/index.js"></script>
<form><tw-cord-network name="links"></tw-cord-network><button type="reset">Reset</button></form>
```

Each component folder includes a standalone runtime, declaration, local two-instance demo, README, NOTICE and private preview manifest. Use the host value property rather than constructing HTML. Listen for threadwing-change on the host with a stable handler; remove it when not needed. The form returns JSON string data and disabled controls are omitted.

Do not publish these manifests as registry packages; no license change or package grant is made in this candidate. Preserve prior 70 source/demo/art files and hash-keyed URLs.
