import base64, hashlib, json, re, subprocess
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
c=json.loads((root/'catalog.json').read_text());p=json.loads((root/'art/provenance.json').read_text())
assert c['target']==219 and c['implemented']==118 and 110<=c['live']<=c['implemented']
assert len(c['components'])==118 and len({x['tag'] for x in c['components']})==118
c['components']=c['components'][:6]
assert len({x['tag'] for x in c['components']})==6
allowed={hashlib.sha256((root/l['file']).read_bytes()).hexdigest() for l in p['layers']}
count=0;total=0
for l in p['layers']:
 f=root/l['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==l['sha256'];im=Image.open(f);assert im.mode=='RGBA' and im.getchannel('A').getextrema()==(0,255),l['name']
for x in c['components']:
 f=root/'controls'/x['slug']/'index.js';code=f.read_text();subprocess.run(['node','--check',str(f)],check=True)
 assert re.search(r"customElements\.define\("+re.escape(json.dumps(x['tag'])),code),x
 clean=re.sub(r'data:image/webp;base64,[A-Za-z0-9+/=]+','',code)
 assert not re.search(r'(?m)^\s*import\b|\bimport\s*\(',clean),'runtime import'
 assert not re.search(r'\b(fetch|AudioContext|XMLHttpRequest|WebSocket)\s*\(',clean),'external/audio'
 assert 'prefers-reduced-motion' in code and 'attachShadow' in code
 for m in re.findall(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',code):
  assert hashlib.sha256(base64.b64decode(m)).hexdigest() in allowed,x
  count+=1
 assert len(re.findall(r'data:image/webp;base64,',code))>=3,x
 d=json.loads((f.parent/'package.json').read_text());assert d['private'] is True and d['exports']=={'.':{'types':'./index.d.ts','import':'./index.js'}} and 'dependencies' not in d
 assert (f.parent/'demo.html').exists() and (f.parent/'README.md').exists() and (f.parent/'index.d.ts').exists()
 total+=f.stat().st_size
assert len(allowed)==len(p['layers'])==17
print(f'PASS static: 6 independent self-contained modules, {count} embedded artwork references match 17 original unique alpha WebP layers; {total} total runtime bytes; zero imports/network/audio calls. NOT browser verification.')
