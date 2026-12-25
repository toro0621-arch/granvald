"""水の地図（wmN.png）をページ用に切り出す：python3 wmpack.py 1 3 8 → water.webp と map.json/meta.json の wt"""
import sys,json,os,numpy as np
from PIL import Image
KIND={1:0,3:1,8:2}      # 0=湖、1=川、2=運河
for n in map(int,sys.argv[1:]):
    d='e2page/' if n==1 else f'e2page/maps/{n}/'; a=np.asarray(Image.open('f6/wm1.png' if n==1 else f'wm{n}.png').convert('RGB')); ys,xs=np.where(a[...,0]>12); x0,x1,y0,y1=max(0,xs.min()-4),min(a.shape[1],xs.max()+5),max(0,ys.min()-4),min(a.shape[0],ys.max()+5)
    c=a[y0:y1,x0:x1]; Image.fromarray(c).save(d+'water.webp',quality=90,method=5); f=d+('meta.json' if n==1 else 'map.json'); J=json.load(open(f)); X,Y,LW,LH=J['img']; k=LW/a.shape[1]
    J['wt']=dict(r=[round(X+x0*k,2),round(Y+y0*k,2),round((x1-x0)*k,2),round((y1-y0)*k,2)],k=KIND[n]); json.dump(J,open(f,'w'),separators=(',',':'),ensure_ascii=False); print(n,c.shape,os.path.getsize(d+'water.webp')//1024,'KB',J['wt'])
