import json,glob,shutil
from PIL import Image
for k,n in dict(gd=7,rf=5,wn=7,kn=7).items():
    f=sorted(glob.glob(f'fnew/{k}_*.png'))[:n] if False else [f'fnew/{k}_{i:02d}.png' for i in range(n)]
    s=Image.new('RGBA',(2560,1600))
    for i,x in enumerate(f): s.paste(Image.open(x).convert('RGBA'),(i%4*640,i//4*800))
    s.save(f'e2page/battle/front_{k}.webp',quality=86,method=4)
shutil.copy('fnew/eye.json','e2page/battle/front.json')
