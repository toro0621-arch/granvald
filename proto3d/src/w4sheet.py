import sys
from PIL import Image
d,names=sys.argv[1],sys.argv[2].split(','); t=260; s=Image.new('RGB',(12*t,2*len(names)*t),(150,165,180))
for a,n in enumerate(names):
    for b,(k,L) in enumerate((('w',range(12)),('r',range(0,24,2)))):
        for c,i in enumerate(L): im=Image.open(f'{d}/{n}_{k}3_{i:02d}.png').convert('RGBA'); w=im.width; im=im.crop((int(w*.08),int(w*.08),int(w*.92),int(w*.92))).resize((t,t),1); s.paste(im,(c*t,(a*2+b)*t),im)
s.save('z1.png')
