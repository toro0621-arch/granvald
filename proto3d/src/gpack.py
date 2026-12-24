"""マップの絵：待機（すぐ読む）と、歩き・走り（あとから読む）を別の画像にまとめる。packnew.py → gpack.py → mini.py の順"""
import json,glob,numpy as np
from PIL import Image
exec(open('wpack.py').read().split("meta={}")[0])
M=json.load(open('e2page/meta.json'))
def cutp(p):
    a=np.asarray(Image.open(p).convert('RGBA')).copy(); W=a.shape[1]; f=np.clip((W-6-np.arange(W))/110,0,1); al=a[...,3].astype('float32'); dk=(a[...,:3].max(2)<40)&(al<215)   # 影のはしを自然に消す
    al=np.where(dk,al*f,al); a[...,3]=np.where(al<10,0,al).astype('uint8'); im=Image.fromarray(a); b=im.getchannel('A').getbbox(); return im.crop(b),b[:2]
for n in('cal','zekt','hound'):
    wd='wfh' if n=='hound' else 'wfn'
    it=[(p.split('_',1)[1][:-4],*cutp(p)) for p in sorted(glob.glob(f'{wd}/{n}_i*.png'))]; s,at=shelf(it,2400); s.save(f'e2page/{n}.webp',quality=86,alpha_quality=90,method=4); M[n]['at']=at
    it=[(p.split('_',1)[1][:-4],*cutp(p)) for p in sorted(glob.glob(f'g3/{n}_[wr]?_??.png'))]; s,at=shelf(it,4000); s.save(f'e2page/{n}_g.webp',quality=86,alpha_quality=90,method=4); M[n]['gt']=at
    M[n]['gd']={k:[round(v,4) for v in json.load(open(f'g3/{n}_{k}.json'))['dist']] for k in 'wr'}; M[n]['run']={'cal':[2,840]}.get(n,[4/3,667]); print(n,len(M[n]['at']),len(at),s.size)
json.dump(M,open('e2page/meta.json','w'),separators=(',',':'))
