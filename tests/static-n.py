from pathlib import Path
import json,re,hashlib,base64,subprocess
from PIL import Image
root=Path(__file__).resolve().parents[1]
cat=json.loads((root/'catalog-expansion-n.json').read_text());p=json.loads((root/'art/provenance-n.json').read_text());assert (cat['target'],cat['priorLive'],cat['expansionImplemented'])==(219,102,8) and 0<=cat['expansionLive']<=8
atlas=Image.open(root/p['original']);assert atlas.mode=='RGBA' and sum(atlas.getchannel('A').histogram()[:17])>400000
assert hashlib.sha256((root/p['original']).read_bytes()).hexdigest()==p['sha256']
assert len(p['layers'])==16 and len({x['sha256'] for x in p['layers']})==16
for l in p['layers']:
 f=root/l['file'];im=Image.open(f).convert('RGBA');assert hashlib.sha256(f.read_bytes()).hexdigest()==l['sha256'];assert list(im.getchannel('A').getextrema())==l['alphaExtrema'];assert im.tobytes()==atlas.crop(l['atlasBox']).tobytes()
refs=0;size=0;tags=set()
for c in cat['components']:
 folder=root/'controls'/c['slug']; f=folder/'index.js';s=f.read_text();tags.add(c['tag'])
 subprocess.run(['node','--check',str(f)],check=True)
 assert 'customElements.define('+json.dumps(c['tag']) in s and 'attachShadow' in s and 'attachInternals' in s and 'prefers-reduced-motion' in s and 'threadwing-change' in s
 art=re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',s)
 assert len(art)==2
 template=json.loads(re.search(r'^const template=(.*);$',s,re.M).group(1))
 layer=next(l for l in p['layers'] if l['slug']==c['slug'] and l['role']=='frame')
 assert f'viewBox="0 0 {layer["width"]} {layer["height"]}" preserveAspectRatio="xMidYMid meet"' in template
 assert '<image class="mechanism"' in template and 'object-fit:contain' in template and '.plot{left:2%;top:4%;width:96%;height:92%' in template
 # Preserve the gallery's public .entry namespace: Playwright locators pierce open shadow roots.
 assert '.plot .entry' not in template and not re.search(r"class(?:Name)?\s*[:=]\s*['\"]entry['\"]",s),c['slug']+' shadow gallery-class collision'
 if c['slug']=='determinant-slate':assert '.plot .matrix-value' in template and "class:'matrix-value'" in s
 assert {hashlib.sha256(base64.b64decode(x)).hexdigest() for x in art}=={l['sha256'] for l in p['layers'] if l['slug']==c['slug']}
 clean=re.sub(r'data:image/webp;base64,[A-Za-z0-9+/=]+','',s)
 assert not re.search(r'(?m)^\s*import\b|\bimport\s*\(|\b(fetch|AudioContext|XMLHttpRequest|WebSocket)\s*\(',clean)
 manifest=json.loads((folder/'package.json').read_text());assert manifest['private'] and 'dependencies' not in manifest
 assert manifest['exports']=={'.':{'types':'./index.d.ts','import':'./index.js'}}
 assert set(manifest['files'])=={'index.js','index.d.ts','README.md','NOTICE.md'}
 assert c['tag'] in (folder/'index.d.ts').read_text()
 assert c['versionKey'] in (folder/'demo.html').read_text()
 assert c['versionKey']==hashlib.sha256(f.read_bytes()).hexdigest()[:12]
 size+=f.stat().st_size;refs+=len(art)
assert len(tags)==8
for name in ['tests/model-n.mjs','tests/browser-n.mjs']:
 if (root/name).exists():subprocess.run(['node','--check',str(root/name)],check=True)
if (root/'catalog.json').exists():
 integrated=json.loads((root/'catalog.json').read_text());assert integrated['target']==219 and integrated['implemented']>=110 and integrated['live']>=102+cat['expansionLive']
 assert len({x['tag'] for x in integrated['components']})==integrated['implemented'] and tags<={x['tag'] for x in integrated['components']}
print(f'PASS 8 unique standalone native elements; {refs} exact embedded references, 16 lossless alpha crops, {size} runtime bytes. Not a browser/typecheck/release claim.')
