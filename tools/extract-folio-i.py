"""Extract exact RGBA sample regions from original Folio I transparent atlas. No compositing or repainting."""
from pathlib import Path
from PIL import Image
import json,hashlib
root=Path(__file__).resolve().parents[1]; atlas=root/'art/original-atlas-i.png'; im=Image.open(atlas); assert im.mode=='RGBA' and im.size==(1536,1024)
names=['priority-dispenser','run-ribbon','check-punch','lap-spool','segment-tray','angle-stage','word-index','match-thread']
out=root/'art/layers-i';out.mkdir(exist_ok=True);layers=[]
# Manually separated bounds from inspected atlas; each visible object has a six-pixel margin.
boxes=[(1,5,391,223),(435,11,727,231),(777,5,1157,227),(1253,9,1521,236),
       (21,257,371,525),(527,256,629,531),(838,246,1082,533),(1318,262,1370,521),
       (12,555,377,775),(546,562,608,773),(823,534,1089,800),(1309,536,1383,799),
       (1,799,390,1016),(530,798,621,1020),(761,816,1147,1009),(1272,836,1417,981)]
assert len(boxes)==16
for i,name in enumerate(names):
 for j,kind in enumerate(['frame','mechanism']):
  box=boxes[2*i+j]
  crop=im.crop(box); assert crop.getchannel('A').getbbox()
  f=out/f'{name}-{kind}.webp';crop.save(f,lossless=True,method=6,exact=True)
  assert Image.open(f).convert('RGBA').tobytes()==crop.tobytes(),name
  layers.append({'file':str(f.relative_to(root)),'slug':name,'role':kind,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'alphaExtrema':list(crop.getchannel('A').getextrema()),'width':crop.width,'height':crop.height,'atlasBox':list(box)})
(root/'art/provenance-i.json').write_text(json.dumps({'original':str(atlas.relative_to(root)),'sha256':hashlib.sha256(atlas.read_bytes()).hexdigest(),'method':'Original transparent ImageGen sprite atlas generated expressly for the reconstructed Folio I. Each layer is an exact, lossless pixel crop of a disjoint inspected region; no referenced or third-party images. This is newly authored source, not restored lost local bytes. Procedural material study preceded this final atlas and is retained separately in the private checkpoint.','generator':'tools/extract-folio-i.py','layers':layers},indent=2)+'\n')
print('PASS 16 exact RGBA sprite crops',im.size,im.getchannel('A').histogram()[0],'fully transparent pixels')
