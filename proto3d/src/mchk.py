"""マップを拡大して見る：python3 mchk.py 話 → c1.png(左半分) c2.png(右半分)。マスの範囲だけ"""
import json,sys
from PIL import Image
n=int(sys.argv[1]); d='e2page/' if n==1 else f'e2page/maps/{n}/'; J=json.load(open(d+('meta.json' if n==1 else 'map.json'))); im=Image.open(d+'ground.webp').convert('RGB'); k=im.width/J['img'][2]; print(im.size,J['img'])
import math
S=6.2;K=S*.5**.5;PX=640/17.5/2;SN=math.sin(math.radians(22));CS=math.cos(math.radians(22))
P=[]
for i in(-1,24):
    for j in(-1,28): x,y=((i-j)+1)*K,(i+j-16)*K; P.append(((300+x*PX-J['img'][0])*k,(403-y*SN*PX-J['img'][1])*k))
x0,x1=min(p[0] for p in P),max(p[0] for p in P); y0,y1=min(p[1] for p in P)-120,max(p[1] for p in P)+60; print([round(v) for v in(x0,y0,x1,y1)])
m=(x0+x1)/2
for q,(a,b) in enumerate(((x0,m+40),(m-40,x1)),1): c=im.crop((int(a),int(y0),int(b),int(y1))); r=1900/c.width; c.resize((1900,int(c.height*r)),1).save(f'c{q}.png')
w=im.copy(); w.thumbnail((1900,1100)); w.save('c0.png')
