import cv2,numpy as np
from PIL import Image
R='/home/claude/granvald/docs/ref/'
def go(sheet,box,k,out,tol,sm):
    a=cv2.imread(R+sheet)[box[1]:box[3],box[0]:box[2]]; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC if k<3 else cv2.INTER_LANCZOS4)
    if sm:   # 小さい絵の拡大：ざらつきをならしてから線をしめる
        for _ in range(2): a=cv2.bilateralFilter(a,7,22,5)
        a=np.clip(a.astype(float)*1.9-cv2.GaussianBlur(a,(0,0),3.2).astype(float)*.9,0,255).astype('uint8')
    h,w=a.shape[:2]; m=np.zeros((h+2,w+2),'uint8'); b=cv2.GaussianBlur(a,(0,0),1.2)
    for x in list(range(2,w-2,6)):
        if b[3,x].min()>195: cv2.floodFill(b,m,(x,3),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    for y in range(2,h-2,6):
        for x in(3,w-4):
            if b[y,x].min()>195 and m[y+1,x+1]==0: cv2.floodFill(b,m,(x,y),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    bg=(m[1:-1,1:-1]>0).astype('uint8')
    # 髪のすき間に残った背景も抜く（上半分だけ）
    c=np.median(a[bg>0],0); near=(np.abs(a.astype(int)-c).max(2)<44).astype('uint8')
    for _ in range(40):
        g=((cv2.dilate(bg,np.ones((9,9),'uint8'))>0)&(near>0))|(bg>0)
        if g.sum()==bg.sum(): break
        bg=g.astype('uint8')
    fg=1-bg; q,l,st,_=cv2.connectedComponentsWithStats(fg,connectivity=4); fg=(l==1+np.argmax(st[1:,4])).astype('uint8'); fg=cv2.erode(fg,np.ones((3,3),'uint8'),iterations=1); al=cv2.GaussianBlur(fg.astype('float32'),(0,0),1.1); al=np.clip((al-.25)/.6,0,1)
    o=np.dstack([a[...,::-1],(al*255).astype('uint8')]); Image.fromarray(o).save(out)
go('empire-01-sheet.png',(444,152,559,328),5,'chr_cal.png',26,True)
go('mob-faces-a.png',(790,116,1126,560),1.8,'chr_zekt.png',26,False)
s=Image.new('RGB',(1300,900),(38,52,94))
for i,n in enumerate(('cal','zekt')): a=Image.open(f'chr_{n}.png'); print(a.size); s.paste(a,(i*620,0),a)
s.save('chr.png')

for n,b in(('cal',(0,0,575,640)),('zekt',(20,20,605,700))): Image.open(f'chr_{n}.png').crop(b).save(f'page/chr_{n}.webp',quality=90,method=5)
