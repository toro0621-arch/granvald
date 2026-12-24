"""ドット風表示用の小さい絵を先に作る（ページで縮小・色かえをしない）。meta.json に mini を足す。最後に実行する"""
import json,numpy as np
from PIL import Image
Q=.62
def sheet(src,rects,out,tint=None,MW=2000,q=84):
    im=Image.open(src).convert('RGBA'); it=[]
    for k,r in rects:
        x,y,w,h=r[:4]; W,H=max(1,round(w*Q)),max(1,round(h*Q)); a=np.asarray(im.crop((x,y,x+w,y+h))).astype('float32')
        if tint: a[...,:3]=np.minimum(255,a[...,:3]*np.float32(tint))
        al=a[...,3:]/255; b=np.concatenate([a[...,:3]*al,a[...,3:]],2).astype('uint8')   # 透明のふちが黒ずまないように
        c=np.asarray(Image.fromarray(b,'RGBa').convert('RGBA').resize((W,H),Image.LANCZOS)); it.append((k,Image.fromarray(c)))
    it.sort(key=lambda f:-f[1].height); x=y=h=0; at={}; pos=[]
    for k,c in it:
        if x+c.width>MW: x=0; y+=h+1; h=0
        at[k]=[x,y,c.width,c.height]; pos.append((c,x,y)); x+=c.width+1; h=max(h,c.height)
    s=Image.new('RGBA',(MW,y+h)); [s.paste(c,(a,b)) for c,a,b in pos]; s.save(out,quality=q,alpha_quality=88,method=5); return at
FOE=(1.24,.84,.60)
M=json.load(open('e2page/meta.json')); mi={}
for n in('cal','zekt','hound','golm','truck'): mi[n]=sheet(f'e2page/{n}.webp',M[n]['at'].items(),f'e2page/{n}_s.webp')
mi['foe']=sheet('e2page/zekt.webp',M['zekt']['at'].items(),'e2page/foe_s.webp',FOE)
mi['gait']={n:sheet(f'e2page/{n}_g.webp',M[n]['gt'].items(),f'e2page/{n}_gs.webp',MW=3000) for n in('cal','zekt','hound')}
o=sheet('e2page/occ.webp',[(i,o['r']) for i,o in enumerate(M['occ'])],'e2page/occ_s.webp'); mi['occ']=[o[i] for i in range(len(M['occ']))]
g=Image.open('e2page/ground.webp').convert('RGB'); g.resize((int(g.width*.8),int(g.height*.8)),Image.LANCZOS).save('e2page/ground_s.webp',quality=82,method=5)
M['mini']=mi; json.dump(M,open('e2page/meta.json','w'),separators=(',',':'))
B=json.load(open('e2page/battle/meta.json'))
for n,t in(('cal',None),('zekt',FOE),('hound',None)):
    a=B[n]['atlas']; at=sheet(f'e2page/battle/{n}.webp',[((k,i),r) for k,v in a.items() for i,r in enumerate(v)],f'e2page/battle/{n}_s.webp',t); B[n]['mini']={k:[at[(k,i)] for i in range(len(v))] for k,v in a.items()}
json.dump(B,open('e2page/battle/meta.json','w'),separators=(',',':'))
g=Image.open('e2page/battle/ground.webp').convert('RGBA'); g.resize((round(1800*Q),round(2200*Q)),Image.LANCZOS).save('e2page/battle/ground_s.webp',quality=84,method=5)
