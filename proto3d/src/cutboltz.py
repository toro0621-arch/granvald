import cv2,numpy as np
from PIL import Image
a=cv2.imread('/home/claude/granvald/docs/ref/empire-01-sheet.png')[643:770,856:969]; a=cv2.resize(a,None,fx=5,fy=5,interpolation=cv2.INTER_LANCZOS4)
for _ in range(2): a=cv2.bilateralFilter(a,7,22,5)
a=np.clip(a.astype(float)*1.9-cv2.GaussianBlur(a,(0,0),3.2).astype(float)*.9,0,255).astype('uint8'); h,w=a.shape[:2]; print(w,h)
m=np.full((h,w),cv2.GC_PR_BGD,'uint8'); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV)
m[(hsv[...,1]>70)|(hsv[...,2]<90)]=cv2.GC_PR_FGD
cv2.fillPoly(m,[np.int32([[90,200],[180,60],[300,40],[430,80],[480,200],[520,300],[480,440],[440,560],[200,560],[130,420],[80,300]])],cv2.GC_FGD)
cv2.fillPoly(m,[np.int32([[0,470],[70,450],[130,480],[190,h],[0,h]])],cv2.GC_FGD); cv2.fillPoly(m,[np.int32([[w,280],[520,330],[500,420],[430,520],[410,h],[w,h]])],cv2.GC_FGD)
m[:20,:]=cv2.GC_BGD; m[:330,:25]=cv2.GC_BGD; m[:190,-50:]=cv2.GC_BGD
b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,8,cv2.GC_INIT_WITH_MASK)
fg=((m==1)|(m==3)).astype('uint8')
c=np.median(a[5:18,60:300].reshape(-1,3),0); near=np.abs(a.astype(int)-c).max(2)<30; ed=np.zeros_like(fg); ed[:240]=1; fg[(near)&(ed>0)&(cv2.erode(fg,np.ones((25,25)))==0)]=0
q,l,st,_=cv2.connectedComponentsWithStats(fg,connectivity=4); fg=(l==1+np.argmax(st[1:,4])).astype('uint8'); al=cv2.GaussianBlur(cv2.erode(fg,np.ones((3,3),'uint8')).astype('float32'),(0,0),1.3); al=np.clip((al-.25)/.6,0,1)
o=Image.fromarray(np.dstack([a[...,::-1],(al*255).astype('uint8')])); o.save('chr_golm.png'); o.save('e2page/battle2/cut_golm.webp',quality=90); f=o.copy(); f.thumbnail((620,520)); f.save('e2page/battle2/face_golm.webp',quality=86)
s=Image.new('RGB',(w*2,h),(120,20,20)); s.paste((20,30,60),(w,0,w*2,h)); s.paste(o,(0,0),o); s.paste(o,(w,0),o); s.save('z1.png')
