"""Extract exact RGBA sample regions from original Folio J transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-j.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['cord-network','coin-counter','weekly-leaf','permutation-rack','domino-jig','automaton-gate','parcel-nest','gear-coupler']
out=root/'art/layers-j';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(35,14,389,257),(411,76,747,204),(765,29,1220,249),(1262,21,1480,253),
       (13,264,433,509),(530,270,641,506),(740,263,1210,504),(1252,283,1497,500),
       (70,520,360,793),(485,528,627,793),(722,520,1210,780),(1255,503,1495,793),
       (20,810,417,1015),(449,824,722,1012),(765,809,1212,1016),(1260,809,1477,1016)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-j.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio J. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio J source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-j.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
