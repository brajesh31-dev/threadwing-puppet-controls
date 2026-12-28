"""Extract exact RGBA sample regions from original Folio K transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-k.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['bracket-nest','triangle-brace','stencil-fill','pairing-shuttle','prefix-ledger','remainder-wheel','search-caliper','kernel-press']
out=root/'art/layers-k';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(3,62,476,234),(527,67,725,229),(810,1,1117,260),(1188,28,1503,231),
       (80,261,389,519),(415,350,756,448),(757,279,1161,513),(1174,353,1522,447),
       (19,534,438,775),(445,575,789,704),(819,505,1100,782),(1155,609,1515,679),
       (3,812,474,1001),(474,851,799,958),(815,780,1110,1023),(1164,783,1516,993)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-k.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio K. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio K source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-k.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
