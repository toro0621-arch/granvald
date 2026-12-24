"""味方3人の顔：設定資料の小さい絵を大きくして、背景を抜く"""
import cv2,numpy as np
from PIL import Image
A=cv2.imread('/home/claude/granvald/docs/ref/empire-01-sheet.png'); out=[]
def go(n,box,K,fg_,bg_):
    x0,y0,x1,y1=box; a=cv2.resize(A[y0:y1,x0:x1],None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4)
    for _ in range(2): a=cv2.bilateralFilter(a,7,22,5)
    a=np.clip(a.astype(float)*1.9-cv2.GaussianBlur(a,(0,0),3.2).astype(float)*.9,0,255).astype('uint8'); h,w=a.shape[:2]
    c=np.median(a[int(h*.25):int(h*.4),4:int(w*.12)].reshape(-1,3),0); d=np.abs(a.astype(int)-c).max(2)
    m=np.where(d>38,cv2.GC_PR_FGD,cv2.GC_PR_BGD).astype('uint8')
    for q in fg_: cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in q])],cv2.GC_FGD)
    for q in bg_: cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in q])],cv2.GC_BGD)
    b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,8,cv2.GC_INIT_WITH_MASK); fg=((m==1)|(m==3)).astype('uint8')
    _,l,st,_=cv2.connectedComponentsWithStats(fg,connectivity=4); fg=(l==1+np.argmax(st[1:,4])).astype('uint8'); al=cv2.GaussianBlur(cv2.erode(fg,np.ones((3,3),'uint8')).astype('float32'),(0,0),1.3); al=np.clip((al-.25)/.6,0,1)
    o=Image.fromarray(np.dstack([a[...,::-1],(al*255).astype('uint8')])); o=o.crop(o.getbbox()); o.thumbnail((620,520)); o.save(f'e2page/battle2/face_{n}.webp',quality=88); out.append(o)
go('bru',(961,161,1059,268),5,[[(.36,.2),(.6,.1),(.78,.2),(.78,.5),(.7,.75),(.42,.75),(.34,.5)],[(.02,.98),(.02,.88),(.32,.78),(.8,.78),(.98,.85),(.98,.98)]],[[(0,0),(.40,0),(.34,.16),(0,.2)],[(0,.2),(.2,.2),(.24,.6),(0,.75)],[(.92,0),(1,0),(1,.7),(.88,.6)]])
go('otto',(1076-0,0,0,0),5,[],[]) if 0 else go('otto',(961,292,1055,398),5,[[(.4,.2),(.6,.08),(.8,.2),(.78,.5),(.62,.65),(.48,.55),(.36,.4)],[(.03,.98),(.03,.85),(.38,.75),(.62,.75),(.92,.92),(.92,.98)]],[[(0,0),(.40,0),(.30,.16),(0,.2)],[(0,.2),(.2,.2),(.24,.6),(0,.7)],[(.92,0),(1,0),(1,.7),(.86,.6)]])
go('mat',(1384,127,1509,252),5,[[(.3,.2),(.5,.08),(.68,.2),(.68,.5),(.6,.7),(.42,.7),(.3,.45)],[(.04,.96),(.2,.68),(.45,.75),(.72,.62),(.94,.75),(.88,.96)]],[[(0,0),(.12,0),(.12,.5),(0,.55)],[(.82,0),(1,0),(1,.5),(.84,.5)]])
s=Image.new('RGB',(1700,560),(30,70,120)); x=0
for o in out: s.paste(o,(x,20),o); x+=560
s.save('z1.png')
