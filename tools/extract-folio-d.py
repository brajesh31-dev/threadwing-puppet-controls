from pathlib import Path
from PIL import Image
import hashlib,json
import argparse, shutil
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate Folio D artwork outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
shutil.copy2(source/'art/original-atlas-d.png',root/'art/original-atlas-d.png')
src=root/'art/original-atlas-d.png'
im=Image.open(src).convert('RGBA')
regions={'pegboard':(5,15,319,322),'peg':(395,20,532,319),'gate':(630,42,924,322),'scene':(930,98,1260,292),'keyboard':(5,340,366,655),'keycap':(390,377,607,625),'gauge':(623,319,990,663),'needle':(1040,365,1208,612),'stamp':(28,650,272,937),'tag':(283,704,582,903),'sortbox':(587,678,1016,923),'token':(1019,682,1250,920),'rack':(5,946,347,1245),'label':(349,1008,622,1182),'star':(627,941,906,1210),'base':(910,973,1263,1214)}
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
