from pathlib import Path
from PIL import Image
import hashlib,json
import argparse, shutil
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate Folio G artwork outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
shutil.copy2(source/'art/original-atlas-g.png',root/'art/original-atlas-g.png')
src=root/'art/original-atlas-g.png'
im=Image.open(src).convert('RGBA')
regions={'gate':(46,0,362,282),'flap':(487,24,735,271),'cam':(836,10,1126,291),'follower':(1243,33,1460,277),'bins':(12,304,457,528),'bead':(520,312,729,514),'board':(837,290,1101,545),'marker':(1224,294,1472,545),'proscenium':(17,532,433,795),'lantern':(493,514,674,800),'rail':(730,606,1137,762),'strip':(1167,622,1526,746),'loom':(40,799,361,1024),'loop':(441,827,690,1018),'shelf':(708,834,1149,1018),'card':(1181,826,1507,1011)}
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
