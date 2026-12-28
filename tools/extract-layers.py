from pathlib import Path
from PIL import Image
import hashlib,json
root=Path(__file__).resolve().parents[1]
src=root/'art/threadwing-original-atlas.png'; im=Image.open(src).convert('RGBA')
# Exact original sprite regions; only crop/format conversion. No reused images, no synthetic recolor.
boxes={'torso':[0,0,315,316],'arm':[319,0,630,316],'leg':[632,0,945,316],'crossbar':[946,0,1261,316],
'curtain':[0,319,158,615],'curtain-full':[0,319,315,615],'tassel':[319,319,630,615],'pulley':[632,319,945,615],'spool':[946,319,1261,615],
'scenery':[0,620,315,925],'bird':[319,620,630,925],'moon':[632,620,945,925],'lantern':[946,620,1261,925],
'clamp':[0,930,315,1247],'weight':[319,930,630,1247],'mask':[632,930,945,1247],'tray':[946,930,1261,1247]}
layers=[]
for name,box in boxes.items():
 crop=im.crop(box); alpha=crop.getchannel('A'); bbox=alpha.point(lambda p: 255 if p>16 else 0).getbbox()
 if not bbox: raise ValueError(name)
 x0,y0,x1,y1=bbox;crop=crop.crop((max(0,x0-2),max(0,y0-2),min(crop.width,x1+2),min(crop.height,y1+2)))
 f=root/'art'/'layers'/(name+'.webp');crop.save(f,'WEBP',quality=92,method=6,alpha_quality=100)
 assert Image.open(f).mode=='RGBA',name
 layers.append({'name':name,'originalRegion':box,'size':list(crop.size),'file':f.relative_to(root).as_posix(),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
(root/'art'/'provenance.json').write_text(json.dumps({'original':src.relative_to(root).as_posix(),'sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'method':'Built-in image generation, original transparent sprite atlas; crop and WebP conversion only. No references or third-party assets.','dimensions':list(im.size),'layers':layers},indent=2)+'\n')
print(len(layers),'original raster layers extracted')
