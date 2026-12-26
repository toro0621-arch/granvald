from lib import *
import math,sys,numpy as np,cv2
C=160;N=12;A=Image.new('RGBA',(C*N,C*15),(0,0,0,0))
def line(im):       # 機体と同じように、外がわに細い暗い線
    a=np.asarray(im).astype(np.float32);al=a[...,3]/255;d=cv2.GaussianBlur(cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4))),(3,3),.6);o=np.maximum(al,d);c=(a[...,:3]*al[...,None]+np.float32([20,15,12])*(o-al)[...,None])/np.maximum(o,1/255)[...,None];return Image.fromarray(np.dstack([c,o*255]).clip(0,255).astype(np.uint8),'RGBA')
with Shop() as s:
    for i in range(9):
        for k in range(N):
            t=2*math.pi*k/N;rot=[t,.35*math.sin(t+i),t*(1 if i%2 else -1)+i*.7] if i<6 else [t,t,i]
            if i<6:rot=[t,.5*math.sin(t+i),.45*math.sin(t*1+i*1.3)+i*.6]
            q=dict(w=C,h=C,i=i,rot=rot,fov=8.6 if i<6 else 8.6,ss=3);im=line(s.shot(**q));A.paste(im,(k*C,i*C))
            if i<6:A.paste(s.shot(mask=1,**q),(k*C,(9+i)*C))
a=np.asarray(A).copy();m=a[9*C:];m[...,3]=(m[...,0].astype(int)*m[...,3]//255).astype(np.uint8);m[...,:3]=255;a[9*C:]=m;A=Image.fromarray(a)
A.save('/home/claude/granvald/proto3d/pages/e1map/battle2/deb.webp','WEBP',quality=86,method=5,alpha_quality=88)
B=Image.new('RGB',(C*N,C*12),'#93a6b8');B.paste(A.crop((0,0,C*N,C*9)),(0,0),A.crop((0,0,C*N,C*9)))
for j,(col,sh) in enumerate((('#b0704e',0),('#b8443c',1),('#d9a93a',4))):
    b=np.asarray(A.crop((0,sh*C,C*N,sh*C+C))).astype(float);k=np.asarray(A.crop((0,(9+sh)*C,C*N,(10+sh)*C))).astype(float)[...,3:]/255;c=np.array([int(col[i:i+2],16) for i in(1,3,5)])/255;b[...,:3]*=1-k+k*c;im=Image.fromarray(b.astype(np.uint8),'RGBA');B.paste(im,(0,(9+j)*C),im)
B.save('/tmp/sh.jpg',quality=90)
