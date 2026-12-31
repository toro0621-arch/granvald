"""締めのカットのぼけた背景 plate.jpg を、新しい背景の層から作る"""
import json,numpy as np,cv2
from PIL import Image; O='/home/claude/granvald/proto3d/pages/e1map/battle2/'; M=json.load(open(O+'meta.json'))['bg']; W0,H0=3000,1250      # 横長の画面でもくり返しが見えない幅
X,Y0,Y1=1300,330,800; s=H0/(Y1-Y0); w=int(W0/s)
def ly(n,y0,y1,x,per=4000):
    m=np.array(Image.open(O+n).convert('RGBA')).astype('f4'); m[...,:3]*=m[...,3:]/255; R=m.shape[1]/per; m=np.roll(m,-int(x*R),1)[:,:int(w*R)]; p=np.zeros((H0,W0,4),'f4'); A=np.float32([[W0/m.shape[1],0,0],[0,(y1-y0)*s/m.shape[0],(y0-Y0)*s]]); return cv2.warpAffine(m,A,(W0,H0),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE if n[:3]=='sky' else cv2.BORDER_CONSTANT)
o=ly('sky3.webp',-20,800,900,3000)[...,:3]; o[o.sum(2)==0]=(197,212,226)
for k,b in(('f',3),('e',5),('d',7),('c',10)): p=ly(f'bg3_{k}.webp',*M[k],X+dict(f=300,e=0,d=0,c=330)[k]); p=cv2.GaussianBlur(p,(0,0),b*1.1); o=o*(1-p[...,3:]/255)+p[...,:3]
Image.fromarray(np.clip(o,0,255).astype('u1')).save(O+'plate.jpg',quality=88); print(W0,H0)
