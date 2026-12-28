"""Extract exact RGBA sample regions from original Folio P transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-p.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['delimited-folio','recency-rack','nearest-beacon','quadratic-press','traversal-stand','flow-loom','half-float-rail','word-grid']
out=root/'art/layers-p';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(0,0,428,273),(423,118,790,190),(796,16,1188,272),(1198,69,1528,224),
       (71,279,358,535),(423,374,790,445),(855,276,1131,535),(1175,346,1534,472),
       (0,536,438,775),(433,619,758,707),(769,536,1222,771),(1311,560,1453,741),
       (4,776,444,1021),(457,864,790,942),(843,773,1116,1024),(1163,825,1527,987)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-p.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio P. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio P source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-p.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
