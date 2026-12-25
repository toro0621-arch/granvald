"""walk4.py の絵をページ用にまとめる： python3 w4pack.py cannon graywolf  → e2page/units/<名前>*.webp と units.json"""
import json,glob,os,sys,numpy as np
from PIL import Image
exec(open('wpack.py').read().split("meta={}")[0]); src=open('gpack.py').read(); exec(src[src.index('def cutp'):src.index("for n in(")])
s=open('mini.py').read(); exec(s[:s.index("FOE=")])
os.makedirs('e2page/units',exist_ok=True); J='e2page/units.json'; Q=.83; PPU=640/17.5*.75; O=json.load(open(J)) if os.path.exists(J) else {}
RUN={'cannon':[4/3,760],'graywolf':[4/3,880]}; WK={'cannon':1080,'graywolf':1250}
for n in sys.argv[1:]:
    m=json.load(open(f'w4/{n}.json')); u=O[n]=dict(org=m['org'],s=PPU,gd={k:[round(v,4) for v in m[k]] for k in 'wr'},run=RUN[n],wc=WK[n],mini={})
    for k,pt,MW,out in(('at','i*',2400,''),('gt','[wr]?_??',4000,'_g')):
        it=[(p.split(n+'_')[1][:-4],*cutp(p)) for p in sorted(glob.glob(f'w4/{n}_{pt}.png'))]; sh,at=shelf(it,MW); assert max(sh.size)<8200,sh.size; f=f'e2page/units/{n}{out}'; sh.save(f+'.webp',quality=86,alpha_quality=90,method=4); u[k]=at
        u['mini'][k]=sheet(f+'.webp',at.items(),f+'s.webp' if out else f+'_s.webp',MW=2000 if k=='at' else 3000); print(n,k,len(at),sh.size,os.path.getsize(f+'.webp')//1024,'KB')
json.dump(O,open(J,'w'),separators=(',',':'))
