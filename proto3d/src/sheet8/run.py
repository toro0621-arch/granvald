import sys
from v8 import *
n=sys.argv[1]
B={'ln':[(20,10,330,362),(345,10,680,362),(690,10,1000,362),(1040,10,1340,362),(20,385,330,727),(345,385,680,727),(690,385,1000,727),(1020,385,1340,727)],
   'ew':[(45,5,330,360),(345,5,665,360),(680,5,1000,360),(1015,5,1300,360),(45,385,330,716),(345,385,665,716),(680,385,1000,716),(1015,385,1300,716)],
   'sz':[(50,8,335,352),(350,8,665,352),(680,8,995,352),(1010,8,1300,352),(50,378,335,718),(350,378,665,718),(680,378,995,718),(1010,378,1300,718)]}
B['szb']=B['sz'];R={'ln':'ln/ref/v8.jpg','ew':'ew/ref/v8.jpg','sz':'sz/ref/v8.jpg','szb':'sz/ref/v8b.jpg'}
if __name__=='__main__':
    m=Model(sys.argv[2] if len(sys.argv)>2 else n+'.npz');Cc=cells('/home/claude/z/'+R[n],B[n]);out=[];sc=[]
    S={'ln':204,'ew':170,'sz':181.5,'szb':180.5}[n]
    if len(sys.argv)>3:S=float(sys.argv[3])
    fs=[fit2(m,Cc[i],AZ[i],S,i%2==1) for i in range(8)]
    for i,f in enumerate(fs):
        C,M=Cc[i];H,W=M.shape;im,A,b,_=draw(m,f,W,H);print(NM[i],[round(x,2) for x in f]);o=overlay(C,M,A);out.append((C,im,o,M))
    json.dump([list(map(float,f)) for f in fs],open(n+'_fit.json','w'))
    for h,I in(('a',(0,1,2,3)),('b',(4,5,6,7))):
        rows=[]
        for t in range(3):rows.append(np.hstack([cv2.copyMakeBorder(cv2.resize(out[i][t],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),0,720-out[i][t].shape[0]//2,0,680-out[i][t].shape[1]//2,cv2.BORDER_CONSTANT,value=(255,255,255)) for i in I]))
        a=np.vstack(rows);cv2.imwrite(f'{n}_{h}.png',cv2.resize(a,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA))
