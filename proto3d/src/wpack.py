import json,glob,math,numpy as np
from PIL import Image,ImageFilter
def shelf(items,MW):
    items=sorted(items,key=lambda f:-f[1].height); x=y=h=0; pos=[]; at={}
    for k,im,ex in items:
        if x+im.width>MW: x=0;y+=h+2;h=0
        pos.append((im,x,y)); at[k]=[x,y,im.width,im.height,*ex]; x+=im.width+2; h=max(h,im.height)
    s=Image.new('RGBA',(MW,y+h)); [s.paste(i,(a,b)) for i,a,b in pos]; return s,at
meta={}
for n in('cal','zekt'):
    it=[]
    for p in sorted(glob.glob(f'wf/{n}_*.png')):
        im=Image.open(p).convert('RGBA'); al=im.getchannel('A').point(lambda v:0 if v<10 else v); im.putalpha(al); b=al.getbbox(); it.append((p.split('_',1)[1][:-4],im.crop(b),b[:2]))
    s,at=shelf(it,3300); s.save(f'walkpage/{n}.webp',quality=86,alpha_quality=90,method=4); meta[n]=dict(at=at,org=json.load(open(f'wf/{n}.json'))['org']); print(n,s.size,len(it))
g=Image.open('g.png').convert('RGBA'); G=np.asarray(g); ids=np.load('ids.npy'); J=json.load(open('ids.json')); it=[]
for i,o in enumerate(J['ids'],1):
    m=ids==i
    if m.sum()<30: continue
    ys,xs=np.where(m); x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3
    a=Image.fromarray((m[y0:y1,x0:x1]*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6))
    c=Image.fromarray(G[y0:y1,x0:x1].copy()); c.putalpha(a); it.append((str(i),c,(int(x0),int(y0))))
s,at=shelf(it,3000); s.save('walkpage/occ.webp',quality=86,method=4); print('occ',s.size,len(it))
meta['occ']=[dict(r=at[str(i)],y=round(o['y'],2),k=o['k'][0]) for i,o in enumerate(J['ids'],1) if str(i) in at]
S=6.2;R=math.sqrt(.5); big=[(o['x'],o['y']) for o in J['ids'] if o['k']=='tree' or(o['k']=='rock' and o['s']>.62)]; cells=[]
for i,j,h in J['cells']:
    x,y=(i-j)*S*R,(i+j)*S*R
    if abs(x)>21 or y>21 or y<-64: continue
    bad=any(max(abs((a-x)*R+(b-y)*R),abs((b-y)*R-(a-x)*R))<S/2+.15 for a,b in big); 
    if not bad: cells.append([i,j,h])
meta['cells']=cells; json.dump(meta,open('walkpage/meta.json','w'),separators=(',',':')); print('歩けるマス',len(cells))
import shutil
for f in('ground.webp','sky.jpg','ernst.png','soldier.png'): shutil.copy('page/'+f,'walkpage/'+f)
