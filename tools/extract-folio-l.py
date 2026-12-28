"""Extract exact RGBA sample regions from original Folio L transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-l.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['carry-rack','mirror-stencil','precedence-loom','huffman-tree','affine-jig','quartile-press','latin-folio','cycle-spool']
out=root/'art/layers-l';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(29,20,437,243),(456,70,752,201),(822,5,1092,255),(1184,62,1501,214),
       (18,272,445,495),(454,313,748,482),(758,276,1170,486),(1275,282,1440,481),
       (78,504,352,760),(443,570,699,704),(738,522,1173,740),(1194,574,1498,690),
       (86,763,344,1011),(482,763,612,996),(779,751,1053,1024),(1142,824,1487,956)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-l.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the new Folio L. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. Newly authored Folio L source. Each independent material silhouette is generated expressly for the associated control.','generator':'tools/extract-folio-l.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
