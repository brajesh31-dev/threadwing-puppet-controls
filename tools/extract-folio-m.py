"""Extract exact RGBA sample regions from original Folio M transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-m.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['route-stage','life-stencil','prime-plate','interleave-rail','best-span','path-count-loom','scatter-frame','elimination-carousel']
out=root/'art/layers-m';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(0,38,453,264),(503,0,740,285),(830,8,1102,280),(1235,20,1437,285),
       (0,292,457,504),(461,346,759,438),(762,302,1170,500),(1172,347,1527,452),
       (0,537,457,725),(456,550,801,678),(837,508,1092,747),(1135,567,1528,697),
       (83,748,362,1019),(525,750,669,1019),(794,748,1075,1024),(1118,837,1525,932)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-m.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio M. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio M source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-m.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
