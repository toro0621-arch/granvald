import json,glob,sys
from PIL import Image, ImageEnhance
src=sys.argv[1]; meta={}
for n in('cal','zekt'):
    m=json.load(open(f'{src}/{n}.json')); fr=[]
    for p in sorted(glob.glob(f'{src}/{n}_*.png')):
        a,i=p.split('/')[-1][len(n)+1:-4].rsplit('_',1); im=Image.open(p).convert('RGBA')
        al=im.getchannel('A').point(lambda v:0 if v<10 else v); im.putalpha(al); b=al.getbbox(); fr.append((a,int(i),im.crop(b),b))
    fr.sort(key=lambda f:-f[2].height); MW=3600; x=y=h=0; pos=[]; at={}
    for a,i,im,b in fr:
        if x+im.width>MW: x=0;y+=h+2;h=0
        pos.append((im,x,y)); at.setdefault(a,{})[i]=[x,y,im.width,im.height,b[0],b[1]]; x+=im.width+2; h=max(h,im.height)
    s=Image.new('RGBA',(MW,y+h)); [s.paste(im,(x,y)) for im,x,y in pos]; s.save(f'page/{n}.webp',quality=86,alpha_quality=90,method=4); m['atlas']={a:[v[i] for i in sorted(v)] for a,v in at.items()}; meta[n]=m; print(n,s.size,len(fr))
json.dump(meta,open('page/meta.json','w'),separators=(',',':'))
R='/home/claude/granvald/assets/'
Image.open('g.png').convert('RGBA').save('page/ground.webp',quality=88); b=Image.open(R+'bg/battle_plain.jpg').convert('RGB').resize((1320,866),Image.LANCZOS); b.save('page/sky.jpg',quality=88)
for f in('ernst','soldier'): Image.open(R+f'faces/{f}.png').convert('RGBA').save(f'page/{f}.png')
