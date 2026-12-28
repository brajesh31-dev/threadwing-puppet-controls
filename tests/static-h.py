from pathlib import Path
import base64,hashlib,json,re,subprocess
from PIL import Image
root=Path(__file__).resolve().parents[1]
cat=json.loads((root/'catalog-expansion-h.json').read_text());prov=json.loads((root/'art/provenance-h.json').read_text())
assert (cat['target'],cat['priorLive'],cat['expansionImplemented'])==(219,54,8) and 0<=cat['expansionLive']<=8
existing={'tw-puppet-salute','tw-thread-tension','tw-scene-cradle','tw-cue-clamp','tw-prop-rail','tw-curtain-wind-timer','tw-bobbin-stepper','tw-joint-window','tw-pose-rack','tw-stage-hatch','tw-cue-ribbon','tw-mask-archive','tw-cord-ledger','tw-script-scroll','tw-cue-timeline','tw-prop-cabinet','tw-proof-checklist','tw-counterweight-balance','tw-folio-index','tw-enamel-palette','tw-cloth-comparator','tw-revision-tile','tw-pegboard-layout','tw-shortcut-key','tw-unit-gauge','tw-label-proof','tw-workshop-sort','tw-hanging-priority','tw-branch-gate','tw-craft-rubric','tw-calendar-leaf','tw-call-clock','tw-stage-coordinate','tw-bundle-check','tw-pigment-blend','tw-line-compositor','tw-literal-proof','tw-outline-rack','tw-aspect-jig','tw-fraction-wheel','tw-tray-assignment','tw-snap-rail','tw-draw-cabinet','tw-expression-strip','tw-contrast-lens','tw-margin-diff','tw-hysteresis-gate','tw-response-cam','tw-sample-bins','tw-path-puzzle','tw-logic-lantern','tw-overlap-rail','tw-set-loom','tw-sort-shelf'}
tags={c['tag'] for c in cat['components']};assert len(tags)==8 and not(tags&existing)
assert hashlib.sha256((root/prov['original']).read_bytes()).hexdigest()==prov['sha256']
allowed={l['sha256'] for l in prov['layers']};assert len(allowed)==len(prov['layers'])==16
for l in prov['layers']:
 f=root/l['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==l['sha256'];im=Image.open(f);assert im.mode=='RGBA' and list(im.getchannel('A').getextrema())==l['alphaExtrema'] and l['alphaExtrema'][0]<l['alphaExtrema'][1]
refs=0;total=0
for c in cat['components']:
 folder=root/'controls'/c['slug'];f=folder/'index.js';code=f.read_text()
 subprocess.run(['node','--check',str(f)],check=True);assert 'customElements.define('+json.dumps(c['tag']) in code
 data=re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',code)
 assert len(data)>=1,c['slug']
 for b in data:assert hashlib.sha256(base64.b64decode(b)).hexdigest() in allowed
 refs+=len(data);total+=f.stat().st_size
 clean=re.sub(r'data:image/webp;base64,[A-Za-z0-9+/=]+','',code)
 assert not re.search(r'(?m)^\s*import\b|\bimport\s*\(',clean)
 assert not re.search(r'\b(fetch|AudioContext|XMLHttpRequest|WebSocket)\s*\(',clean)
 assert 'prefers-reduced-motion' in code and 'attachShadow' in code
 manifest=json.loads((folder/'package.json').read_text());assert manifest['private'] and manifest['exports']=={'.':{'types':'./index.d.ts','import':'./index.js'}} and 'dependencies' not in manifest
 assert set(manifest['files'])=={'index.js','index.d.ts','README.md','NOTICE.md'}
 assert f.parent.joinpath('demo.html').exists() and f.parent.joinpath('index.d.ts').exists()
 assert c['tag'] in f.parent.joinpath('index.d.ts').read_text()
subprocess.run(['node','--check',str(root/'tests/browser-h.mjs')],check=True)
print(f'PASS static: 8 unique additional modules, {refs} inline art references match 16 original alpha WebPs; {total} runtime bytes; unique exports/manifest/declaration paths; no runtime imports/network/audio. NOT browser or TypeScript compiler verification.')
