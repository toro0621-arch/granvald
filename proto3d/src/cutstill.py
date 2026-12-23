# カットイン用：元の絵（変形なし）と、目元に影を落とした絵の2枚だけ
import numpy as np
from PIL import Image
P={'cal':((0,0,575,640),[(187,311),(318,291)]),'zekt':((20,20,605,700),[(272,285),(420,308)])}
for n,(b,e) in P.items():
    im=np.asarray(Image.open(f'chr_{n}.png').crop(b)).astype(float); h,w=im.shape[:2]; pad=36; Y,X=np.mgrid[0:h,0:w]
    mx=(e[0][0]+e[1][0])/2; my=(e[0][1]+e[1][1])/2; yy=Y-(my+(X-mx)*(e[1][1]-e[0][1])/(e[1][0]-e[0][0])); t=np.clip((yy-28)/34,0,1); band=1-t*t*(3-2*t)
    sh=im.copy(); sh[...,:3]*=1-band[...,None]*np.array([.66,.60,.42]); s=Image.new('RGBA',((w+pad*2)*2,h+pad))
    for i,f in enumerate((sh,im)): s.paste(Image.fromarray(f.astype('uint8')),(i*(w+pad*2)+pad,pad))
    s.save(f'page/chr_{n}.webp',quality=93,method=5); print(n,s.size)
