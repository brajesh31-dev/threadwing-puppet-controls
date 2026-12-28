from pathlib import Path
from PIL import Image
import hashlib,json
import argparse, shutil
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate Folio F artwork outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
shutil.copy2(source/'art/original-atlas-f.png',root/'art/original-atlas-f.png')
src=root/'art/original-atlas-f.png'
im=Image.open(src).convert('RGBA')
regions={'frame':(7,0,484,285),'arm':(527,2,749,271),'dial':(829,0,1127,288),'wedge':(1272,86,1435,239),'tray':(5,309,485,495),'token':(533,327,685,490),'rail':(725,332,1285,481),'shoe':(1358,345,1474,453),'dispenser':(35,506,396,760),'cards':(451,551,703,725),'adder':(767,503,1228,760),'receipt':(1280,535,1488,733),'viewer':(27,762,442,1019),'loupe':(499,785,666,1009),'dualframe':(741,766,1226,1024),'pencil':(1362,774,1409,1011)}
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
