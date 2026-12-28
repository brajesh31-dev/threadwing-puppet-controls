from pathlib import Path
from PIL import Image
import hashlib,json
import argparse, shutil
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate Folio C artwork outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
shutil.copy2(source/'art/original-atlas-c.png',root/'art/original-atlas-c.png')
src=root/'art/original-atlas-c.png'
im=Image.open(src).convert('RGBA')
regions={'timeline':(20,174,750,280),'carriage':(518,82,618,175),'cabinet':(788,0,1093,285),'drawer':(1137,107,1508,277),'booklet':(9,325,450,533),'pointer':(466,400,778,457),'press':(805,286,1098,550),'sheet':(1171,311,1507,542),'beam':(20,600,480,672),'weight':(539,551,694,752),'palette':(803,548,1032,771),'red-cloth':(1090,573,1535,755),'sage-cloth':(0,779,390,1007),'blue-cloth':(391,782,772,1003),'tile':(794,774,1040,1018),'projector':(1105,755,1536,1024)}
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
(root/'art/provenance.json').write_text(json.dumps({'original':str(src.relative_to(root)),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'size':list(im.size),'method':'Original built-in generated atlas; exact cropping and alpha WebP conversion; no reused assets. Source has nonuniform semitransparent background; layer crop retains it.','layers':layers},indent=2)+'\n')
print(len(layers),'original independent crops')
