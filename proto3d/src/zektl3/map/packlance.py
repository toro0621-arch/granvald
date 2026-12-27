"""ゼクト・ランスの絵をまとめる：packlance.py e1mapフォルダ srcフォルダ 絵の作業フォルダ(lm)"""
import sys,glob,json,os,math
P,S,D=map(os.path.abspath,sys.argv[1:4]);os.chdir(S)
import numpy as np
from PIL import Image
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index("M=json")])
S_=640/23;U=json.load(open(P+'/units.json'));K='lance'
C=U[K]={'org':U['ehre']['org'],'s':S_};nm=lambda p:os.path.basename(p)[len(K)+1:-4]
def grade(im):
    """小さく出したとき灰色に見えないように、鉄は暗く冷たい色へ、紺は少し濃く"""
    a=np.asarray(im.convert('RGBA')).astype(np.float32)/255;c=a[...,:3];l=c@np.array([.30,.59,.11],np.float32);b=c[...,2]-c[...,0];w=lambda x,p,q:np.clip((x-p)/(q-p),0,1)
    blue=w(b,.035,.09)[...,None];gold=w(-b,.12,.22)[...,None];iron=(1-blue)*(1-gold)*(1-w(l,.62,.78))[...,None]
    L=l[...,None];n=L+(c-L)*(1+.42*blue);n=n*(1-.05*blue);cool=L*np.array([.90,.96,1.08],np.float32)*.80;n=n*(1-iron)+cool*iron
    a=np.concatenate([np.clip(n,0,1),a[...,3:]],2);return Image.fromarray((a*255+.5).astype(np.uint8),'RGBA')
_cp=cutp
def cutp(p):r=list(_cp(p));i=[k for k,v in enumerate(r) if hasattr(v,'convert')][0];r[i]=grade(r[i]);return tuple(r)
gd=lambda k:[round(v/2,4) for v in json.load(open(f'{D}/sp/{k}/run.json'))['dist'][:48:4]]
C['gd']={'w':gd('w'),'r':gd('r')};C['run']=U['ehre']['run'];C['wc']=U['ehre']['wc'];C['mini']={}
for pat,out,W,key in(('i',K,2400,'at'),('[rw]',K+'_g',4000,'gt')):
    it=[(nm(p),*cutp(p)) for p in sorted(glob.glob(f'{D}/f/{K}_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/units/{out}.webp',quality=86,alpha_quality=90,method=4);C[key]=at;print(out,sh.size,len(at))
    C['mini'][key]=sheet(f'{P}/units/{out}.webp',at.items(),f'{P}/units/{K}_{"s" if key=="at" else "gs"}.webp',**({} if key=='at' else {'MW':3000}))
json.dump(U,open(P+'/units.json','w'),separators=(',',':'))
