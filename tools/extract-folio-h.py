from pathlib import Path
from PIL import Image
import hashlib,json
import argparse, shutil
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate Folio H artwork outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
shutil.copy2(source/'art/original-atlas-h.png',root/'art/original-atlas-h.png')
src=root/'art/original-atlas-h.png'
im=Image.open(src).convert('RGBA')
regions={'slate':(10,0,347,270),'hinge':(405,20,675,257),'rack':(719,36,1086,250),'strip':(1091,69,1448,222),'cabinet':(55,274,306,546),'card':(381,318,703,532),'booklet':(728,296,1087,544),'pointer':(1212,274,1337,546),'press':(33,545,320,825),'receipt':(381,585,707,788),'seal':(796,545,1025,810),'ticket':(1102,602,1436,777),'plotboard':(37,820,321,1086),'bead':(433,895,645,1008),'calendar':(720,819,1088,1086),'pin':(1190,864,1338,1039)}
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
