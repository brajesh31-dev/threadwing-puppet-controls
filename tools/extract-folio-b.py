from pathlib import Path
from PIL import Image
import hashlib,json
import argparse
source=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description='Recreate folio B art outside live source')
parser.add_argument('--output',required=True,type=Path)
root=parser.parse_args().output.resolve()
assert not root.exists() and not root.is_relative_to(source), 'Choose a new isolated directory outside the repository'
(root/'art/layers').mkdir(parents=True)
import shutil
shutil.copy2(source/'art/original-atlas-b.png',root/'art/original-atlas-b.png')
src=root/'art/original-atlas-b.png';im=Image.open(src).convert('RGBA')
w,h=im.size
# Exact rectangular crop from original generated sheet, preserving source alpha.
names=[['bobbin','coil','track','stop'],['bow','wide','seated','rack'],['hatch','drawer','ribbon','pin'],['sage-mask','rust-mask','blue-mask','scroll']]
ys=[0,313,636,948,h]
xs=[0,315,630,945,w]
layers=[]
for row,line in enumerate(names):
 for col,name in enumerate(line):
  box=(xs[col],ys[row],xs[col+1],ys[row+1])
  crop=im.crop(box)
  bbox=crop.getchannel('A').point(lambda a:255 if a>20 else 0).getbbox()
  if not bbox:raise ValueError(name)
  a,b,c,d=bbox;crop=crop.crop((max(0,a-2),max(0,b-2),min(crop.width,c+2),min(crop.height,d+2)))
  out=root/'art/layers'/f'{name}.webp';crop.save(out,'WEBP',quality=91,method=4,alpha_quality=100)
  check=Image.open(out);assert check.mode=='RGBA' and check.getchannel('A').getextrema()==(0,255),name
  layers.append({'name':name,'region':list(box),'dimensions':list(check.size),'file':str(out.relative_to(root)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()})
(root/'art/provenance.json').write_text(json.dumps({'original':str(src.relative_to(root)),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'method':'Built-in original transparent product sprite atlas; crop and alpha WebP format conversion only; no external images or reused prior source/art','size':[w,h],'layers':layers},indent=2)+'\n')
print(len(layers),'original independent alpha layers')
