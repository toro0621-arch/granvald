import json,glob
from PIL import Image
import numpy as np
exec(open('wpack.py').read().split("meta={}")[0])
# 戦闘中の姿
s0=open('pack.py').read().split("json.dump(meta")[0].replace("src=sys.argv[1]","src='frn'").replace("page/","e2page/battle/"); exec(s0); exec(s0.replace("('cal','zekt')","('hound',)").replace('meta={}','').replace('frn','frh')); json.dump(meta,open('e2page/battle/meta.json','w'),separators=(',',':'))
# マップの姿
M=json.load(open('e2page/meta.json'))
for n in('cal','zekt','hound'):
    M[n].pop('s',None); wd='wfh' if n=='hound' else 'wfn'; it=[]
    for p in sorted(glob.glob(f'{wd}/{n}_*.png')):
        im=Image.open(p).convert('RGBA'); al=im.getchannel('A').point(lambda v:0 if v<10 else v); im.putalpha(al); b=al.getbbox(); it.append((p.split('_',1)[1][:-4],im.crop(b),b[:2]))
    s,at=shelf(it,3300); s.save(f'e2page/{n}.webp',quality=86,alpha_quality=90,method=4); o=M[n]['at']; print(n,s.size,len(it),set(o)==set(at)); M[n].update(at=at,org=json.load(open(f'{wd}/{n}.json'))['org'])
json.dump(M,open('e2page/meta.json','w'),separators=(',',':'))
# 盗賊色のゼクトのアップ（戦闘画面の色かえと同じ式。赤い目はそのまま）
E_=json.load(open('fnew/eye.json')); E_.update({k:v for k,v in json.load(open('fnew/eyez.json')).items()}); E_.update(json.load(open('fnew/eyeh.json'))); json.dump(E_,open('e2page/battle/front.json','w'))
for k in('za','zr'):
    s=Image.new('RGBA',(2560,1600))
    for i in range(5):
        a=np.asarray(Image.open(f'fnew/{k}_{i:02d}.png').convert('RGBA')).copy(); c=a[...,:3].astype('float32'); red=(c[...,0]>c[...,1]*1.7)&(c[...,0]>90); t=np.clip(c*np.float32([.98,.66,.47])*1.12,0,255); a[...,:3]=np.where(red[...,None],c,t).astype('uint8'); s.paste(Image.fromarray(a),(i%4*640,i//4*800))
    s.save(f'e2page/battle/front_{k}.webp',quality=86,method=4)

for k in('ha','hr'):
    s=Image.new('RGBA',(2560,1600))
    for i in range(5): s.paste(Image.open(f'fnew/{k}_{i:02d}.png').convert('RGBA'),(i%4*640,i//4*800))
    s.save(f'e2page/battle/front_{k}.webp',quality=86,method=4)
