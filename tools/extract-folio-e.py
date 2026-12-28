from pathlib import Path
from PIL import Image
import hashlib,json
import argparse, shutil
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate Folio E artwork outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
shutil.copy2(source/'art/original-atlas-e.png',root/'art/original-atlas-e.png')
src=root/'art/original-atlas-e.png'
im=Image.open(src).convert('RGBA')
regions={'calendar':(0,0,350,322),'marker':(358,43,683,289),'clock':(697,0,1024,322),'hand':(1117,7,1196,310),'board':(0,315,321,635),'puppet':(321,354,655,608),'drawers':(650,317,1019,636),'latch':(1030,373,1280,608),'redjar':(38,633,280,925),'bluejar':(324,635,566,925),'frame':(589,642,966,908),'spacer':(973,744,1281,822),'loupe':(4,925,320,1222),'proofcard':(322,954,619,1210),'tree':(623,916,1001,1222),'tag':(1020,917,1270,1218)}
layers=[]
for name,box in regions.items():
 crop=im.crop(box)
 # Preserve generated alpha; 254 instead of 255 is a source property, not synthesized pixels.
 bbox=crop.getchannel('A').point(lambda a:255 if a>20 else 0).getbbox()
 if not bbox: raise ValueError(name)
 a,b,c,d=bbox
 crop=crop.crop((max(0,a-2),max(0,b-2),min(crop.width,c+2),min(crop.height,d+2)))
 out=root/'art/layers'/f'{name}.webp';crop.save(out,'WEBP',quality=91,method=4,alpha_quality=100)
 q=Image.open(out);assert q.mode=='RGBA',name
 layers.append({'name':name,'region':list(box),'dimensions':list(q.size),'alphaExtrema':list(q.getchannel('A').getextrema()),'file':str(out.relative_to(root)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
(root/'art/provenance.json').write_text(json.dumps({'original':str(src.relative_to(root)),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'size':list(im.size),'method':'Original built-in generated atlas; exact cropping and alpha WebP conversion; no reused assets. Original alpha retained.','layers':layers},indent=2)+'\n')
print(len(layers),'original independent crops')
