import json,shutil,numpy as np
from PIL import Image,ImageFilter
Q=3816/2740   # 1論理ピクセルあたりの絵の細かさ
g=Image.open('e2.png').convert('RGBA'); G=np.asarray(g).copy(); c=G[...,:3].astype(float); c=255*np.power(c/255,.90); G[...,:3]=np.clip(c,0,255).astype('uint8'); 
TOP=-327.0
def haze(A,ys):   # 奥（上）ほど空の色に霞ませる
    f=np.clip((-70-ys)/690,0,1)[:,None,None]**1.15*.62; A[...,:3]=(A[...,:3]*(1-f)+np.array([176,197,216])*f).astype('uint8')
haze(G,TOP+np.arange(G.shape[0])/Q); Image.fromarray(G[...,:3]).save('e2page/ground.webp',quality=85,method=5)
t=np.asarray(Image.open('e2_top.png').convert('RGBA')).copy(); t[...,:3]=np.clip(255*np.power(t[...,:3]/255.,.90),0,255).astype('uint8'); haze(t,-937+np.arange(t.shape[0])/.8); Image.fromarray(t).save('e2page/top.webp',quality=85,method=5)

ids=np.load('e2_ids.npy'); J=json.load(open('e2_ids.json')); it=[]
order=np.argsort(ids,axis=None,kind='stable'); fl=ids.ravel()[order]; W=ids.shape[1]
for i,(k,y) in enumerate(J['ids'],1):
    a,b=np.searchsorted(fl,[i,i+1]); 
    if b-a<30: continue
    p=order[a:b]; ys,xs=p//W,p%W; x0,x1,y0,y1=max(0,xs.min()-2),xs.max()+3,max(0,ys.min()-2),ys.max()+3
    m=Image.fromarray(((ids[y0:y1,x0:x1]==i)*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6)); im=Image.fromarray(G[y0:y1,x0:x1].copy()); im.putalpha(m); it.append((i,im,int(x0),int(y0),k,y))
it.sort(key=lambda f:-f[1].height); MW=3000; x=y=h=0; pos=[]; occ=[]
for i,im,x0,y0,k,yy in it:
    if x+im.width>MW: x=0;y+=h+2;h=0
    pos.append((im,x,y)); occ.append(dict(r=[x,y,im.width,im.height,x0,y0],y=yy,k=k[0])); x+=im.width+2; h=max(h,im.height)
s=Image.new('RGBA',(MW,y+h)); [s.paste(a,(b,c)) for a,b,c in pos]; s.save('e2page/occ.webp',quality=84,method=4); print('occ',s.size,len(occ))
M=json.load(open('walkpage/meta.json')); CS=.9271838546; PX=640/17.5/2
meta=dict(cal=M['cal'],zekt=M['zekt'],occ=occ,cells=J['cells'],smoke=J['smoke'],q=Q,img=[300-g.width/Q/2,403-2.654*CS*PX-g.height/Q/2,g.width/Q,g.height/Q],top=[300-1370,-937,2740,620]); json.dump(meta,open('e2page/meta.json','w'),separators=(',',':')); print(meta['img'])
for f in('cal.webp','zekt.webp'): shutil.copy('walkpage/'+f,'e2page/'+f)
shutil.copy('page/sky.jpg','e2page/sky.jpg')
R='/home/claude/granvald/assets/faces/'
for f in('ernst','bruno','otto','bandit'): Image.open(R+f+'.png').convert('RGBA').save(f'e2page/{f}.png')
