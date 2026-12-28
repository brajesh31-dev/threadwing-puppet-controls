"""Extract exact RGBA sample regions from original Folio N transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-n.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['layer-laminate','token-segmentation','group-ledger','track-allocator','scene-choice','dot-cell','determinant-slate','complex-plane']
out=root/'art/layers-n';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(17,11,441,249),(483,6,681,244),(734,11,1138,250),(1140,64,1531,201),
       (8,278,452,484),(469,269,727,473),(738,259,1192,486),(1220,278,1505,486),
       (10,518,474,745),(550,500,700,751),(799,495,1081,756),(1210,497,1379,759),
       (93,760,379,1016),(478,774,712,1006),(770,764,1054,1019),(1097,825,1519,945)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-n.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio N. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio N source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-n.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
