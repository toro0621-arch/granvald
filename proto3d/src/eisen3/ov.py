"""全身の4面図に、同じ縮尺で重ねる。出力：左=資料 中=モデル 右=重ね（資料の輪郭=赤、モデルの輪郭=青）"""
import sys,os;out=sys.argv[1];sys.argv=['x','none','/dev/null']
OUT=out;exec(open('pv.py').read().split("if name=='head'")[0]);out=OUT
from model import *
import cv2,numpy as np
build('rest');studio()
K=2.6;y0,y1=25,712;H=int((y1-y0)*K)
R=cv2.imread('ref/full.jpg')
def bg(im):   # 背景でない所
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=((h[:,:,2]<185)|(h[:,:,1]>45)).astype(np.uint8)*255;return cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3))),cv2.MORPH_CLOSE,np.ones((7,7)))
for n,d,cx,w in(('F',FR,217,190),('R',RT_,560,150),('B',BA,853,170),('L',LT,1160,150)):
    off={'F':0,'R':-40*FS,'B':0,'L':(1160-1180)*FS*0-0}[n]
    t={'F':(0,0,0),'R':(0,-40*FS,0),'B':(0,0,0),'L':(0,-(LX:=float(os.environ.get('LX','24')))*FS,0)}[n];W=int(2*w*K)
    m=cv2.cvtColor(np.array(cam(d,V(t)+V((0,0,z((y0+y1)/2))),(y1-y0)*FS,W,H)),cv2.COLOR_RGB2BGR)
    if n=='L':cx=1160
    pad=cv2.copyMakeBorder(R,0,0,60,60,cv2.BORDER_REPLICATE);r=cv2.resize(pad[y0:y1,cx-w+60:cx+w+60],(W,H),interpolation=3)
    a=bg(r);b=(np.abs(m.astype(int)-m[3,3].astype(int)).sum(2)>14).astype(np.uint8)*255
    o=cv2.addWeighted(r,.5,m,.5,0);ed=lambda q:cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]
    cv2.drawContours(o,ed(a),-1,(0,0,255),3);cv2.drawContours(o,ed(b),-1,(255,60,0),3)
    for y in range(50,712,50):
        Y=int((y-y0)*K)
        for q in(r,m,o):cv2.line(q,(0,Y),(W,Y),(200,200,0),1)
        cv2.putText(o,str(y),(2,Y-3),0,.6,(0,0,0),2)
    cv2.imwrite(f'{out}_{n}.png',np.hstack([r,m,o]))
