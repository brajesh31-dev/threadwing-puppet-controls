"""Extract exact RGBA sample regions from original Folio Q transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-q.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024) and im.getchannel('A').histogram()[0]>400000
names=['horner-rack','window-sum-slate','partition-tower','line-crossing','gray-code-rail','circle-chord','roman-tablet','sequence-period']
out=root/'art/layers-q';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(17,0,535,303),(630,28,680,290),(775,0,1263,296),(1270,68,1526,237),
(19,304,535,569),(541,389,763,507),(782,296,1254,564),(1280,316,1504,548),
(23,575,530,788),(539,614,775,726),(795,548,1224,810),(1263,639,1527,717),
(13,790,516,1023),(568,815,684,1015),(738,808,1234,1024),(1245,872,1529,944)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box)
  # The two neighboring frames share a few scanlines; remove only pixels
  # belonging to their disjoint adjacent silhouettes, not the target object.
  masks=[]
  if kind=='frame' and name=='line-crossing':masks=[(890,549,1135,564)]
  if kind=='frame' and name=='circle-chord':masks=[(795,548,890,564),(1135,548,1224,564)]
  for x0,y0,x1,y1 in masks:
   alpha=crop.getchannel('A');alpha.paste(0,(x0-box[0],y0-box[1],x1-box[0],y1-box[1]));crop.putalpha(alpha)
  assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box),'neighborMasks':masks})
(root/'art/provenance-q.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio Q. Each layer is a lossless pixel crop of the inspected region. Two overlapping scanline regions use recorded zero-alpha masks to exclude adjacent sprites only; retained original pixel colors are unchanged. No referenced or third-party images. Newly authored Folio Q source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-q.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
