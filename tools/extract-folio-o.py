"""Extract exact RGBA sample regions from original Folio O transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-o.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['hull-frame','packing-choice','probability-shuttle','hanoi-stand','nonogram-strip','product-slate','key-rack','byte-rail']
out=root/'art/layers-o';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(50,0,342,294),(410,104,723,192),(770,31,1160,273),(1189,82,1518,220),
       (11,306,393,544),(402,376,775,476),(773,327,1173,528),(1188,362,1525,493),
       (4,567,415,784),(433,619,800,716),(840,534,1118,800),(1150,617,1525,718),
       (10,808,445,1023),(489,818,674,1009),(718,796,1181,1021),(1203,860,1524,960)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-o.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio O. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio O source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-o.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
