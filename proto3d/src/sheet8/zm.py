"""python3 zm.py <名前> <向き番号> z0 z1 出力 [モデル.npz]  設定画とモデルを、同じ物差し（ワールドの長さ）で並べる"""
import sys;a=sys.argv;sys.argv=['x',a[1]]
from run import *
def panel(n,i,z0,z1,npz=None,S=None,hw=None,PX=760,m=None):
    m=m or Model(npz or n+'.npz');f=json.load(open(n+'_fit.json'))[i];C,M=cells('/home/claude/z/'+R[n],[B[n][i]])[0];H,W=M.shape;f=f[:7]
    im,A,b,_=draw(m,f,W,H);sc,dx,dy=f[3],f[4],f[5];ox,oy=W/2+dx,H/2+dy;Y=lambda z:oy-(z-3.2)*sc;y0,y1=int(max(0,Y(z1))),int(min(H,Y(z0)));k=PX/(y1-y0)
    out=[]
    ed=C.copy();cs,_=cv2.findContours(A,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);cv2.drawContours(ed,cs,-1,(0,0,255),1)
    for p in(C,im,ed):
        q=cv2.resize(p[y0:y1],None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
        for g in np.arange(-3,3.01,.25):
            x=int((ox+g*sc)*k)
            if 0<=x<q.shape[1]:
                cv2.line(q,(x,0),(x,q.shape[0]),(0,170,255) if abs(g)>1e-6 else (0,0,255),1)
                if abs(g*2-round(g*2))<1e-6:cv2.putText(q,f'{g:g}',(x+2,12),0,.42,(0,0,200),1)
        for g in np.arange(0,7.6,.25):
            y=int((Y(g)-y0)*k)
            if 0<=y<q.shape[0]:
                cv2.line(q,(0,y),(q.shape[1],y),(0,200,255),1)
                if abs(g*2-round(g*2))<1e-6:cv2.putText(q,f'{g:g}',(2,y-2),0,.42,(0,0,200),1)
        x0,x1=(0,q.shape[1]) if hw is None else (max(0,int((ox-hw*sc)*k)),min(q.shape[1],int((ox+hw*sc)*k)));out.append(q[:,x0:x1])
    return np.hstack(out)
if __name__=='__main__':
    n=a[1];m=Model(a[6] if len(a)>6 else n+'.npz');Rw=[panel(n,int(i),float(a[3]),float(a[4]),m=m,hw=1.75 if int(i)%4!=2 else 1.5) for i in a[2].split(',')];w=max(r.shape[1] for r in Rw);cv2.imwrite(a[5],np.vstack([cv2.copyMakeBorder(r,0,6,0,w-r.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)) for r in Rw]))
