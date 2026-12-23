# 新しい機体（560px で描いたもの）をまとめる
import json,glob
from PIL import Image
M=json.load(open('e2page/meta.json'))
for n in('hound','golm','truck'):
    it=[]; org=json.load(open(f'wf3/{n}.json'))['org']; k=560/17.5
    for p in sorted(glob.glob(f'wf3/{n}_*.png')):
        im=Image.open(p).convert('RGBA'); al=im.getchannel('A').point(lambda v:0 if v<10 else v); im.putalpha(al); b=al.getbbox(); it.append((p.split('_',1)[1].rsplit('/',1)[-1][len(n)+1:-4] if False else p.split('/')[-1][len(n)+1:-4],im.crop(b),b[:2]))
    it.sort(key=lambda f:-f[1].height); x=y=h=0; at={}; pos=[]
    for a,im,b in it:
        if x+im.width>3000: x=0;y+=h+2;h=0
        pos.append((im,x,y)); at[a]=[x,y,im.width,im.height,*b]; x+=im.width+2; h=max(h,im.height)
    s=Image.new('RGBA',(3000,y+h)); [s.paste(a,(b,c)) for a,b,c in pos]; s.save(f'e2page/{n}.webp',quality=86,alpha_quality=90,method=4); M[n]=dict(at=at,org=org,s=k); print(n,s.size,len(it))
json.dump(M,open('e2page/meta.json','w'),separators=(',',':'))
R='/home/claude/granvald/assets/faces/'
for f in('boltz','mattias'): Image.open(R+f+'.png').convert('RGBA').save(f'e2page/{f}.png')
