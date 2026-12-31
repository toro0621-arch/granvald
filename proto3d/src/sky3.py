"""戦闘の背景・空（磨き直し）。雲を立体の濃さで計算して光を通す。python sky3.py 幅 高さ → mz/N3_sky.png（左右がつながる）"""
import sys,math,numpy as np,numba as nb,cv2
W,H=int(sys.argv[1]),int(sys.argv[2]); OV=W//5
@nb.njit(fastmath=True,inline='always')
def h3(i,j,k): n=(i*374761393+j*668265263+k*2147483647*0+k*1274126177)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/65535.
@nb.njit(fastmath=True)
def vn(x,y,z):
    i=math.floor(x);j=math.floor(y);k=math.floor(z);a=x-i;b=y-j;c=z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);i=int(i);j=int(j);k=int(k)
    def l(p,q,t): return p+(q-p)*t
    return l(l(l(h3(i,j,k),h3(i+1,j,k),a),l(h3(i,j+1,k),h3(i+1,j+1,k),a),b),l(l(h3(i,j,k+1),h3(i+1,j,k+1),a),l(h3(i,j+1,k+1),h3(i+1,j+1,k+1),a),b),c)
Z0,Z1=1.15,2.75
@nb.njit(fastmath=True)
def dens(x,y,z,o):
    if z<Z0 or z>Z1: return 0.
    h=(z-Z0)/(Z1-Z0); s=0.;am=.5;f=.66
    for q in range(o): s+=am*vn(x*f+7.3*q,y*f+3.1*q,z*f*1.25+1.7*q);am*=.5;f*=2.13
    s/=(1-.5**o); cv=vn(x*.17+40,y*.17+9,3.)
    pf=min(1.,h*9)*(1-h)**.55; return max(0.,(s-(.60-.125*cv))*3.6*pf-.10*(h>0.)) 
@nb.njit(parallel=True,fastmath=True)
def ren(W,H,sx,sy,sz):
    O=np.zeros((H,W,3))
    for v in nb.prange(H):
        for u in range(W):
            dx=(u-W/2)/(W*.62); dz=(H*.90-v)/(W*.62)+.012; l=math.sqrt(dx*dx+1+dz*dz); rx,ry,rz=dx/l,1/l,dz/l
            e=max(0.,rz); g=math.exp(-e*4.2); R=.27+(.70-.27)*g;G=.43+(.80-.43)*g;B=.66+(.88-.66)*g
            T=1.;cr=cg=cb=0.
            if rz>.004:
                t0=Z0/rz;t1=min(Z1/rz,t0+26); n=72; st=(t1-t0)/n; jt=h3(u,v,5)*0+vn(u*.71,v*.73,1.)
                for k in range(n):
                    t=t0+(k+jt)*st; x=rx*t+30;y=ry*t;z=rz*t; d=dens(x,y,z,8)
                    if d>.003:
                        s=0.
                        for q in range(5): w=.09*(q+1)*1.25; s+=dens(x+sx*w*q,y+sy*w*q,z+sz*w*q,3)*w
                        li=math.exp(-s*3.2)*.80+math.exp(-s*.7)*.24; pw=1-math.exp(-d*9)*.55; li*=pw; hh=(z-Z0)/(Z1-Z0); am=.30+.25*hh
                        a=1-math.exp(-d*st*7.5); f=1-math.exp(-t*.036); r_=1.02*li+am*.72;g_=.99*li+am*.79;b_=.93*li+am*.92
                        r_=r_+(.74-r_)*f;g_=g_+(.82-g_)*f;b_=b_+(.89-b_)*f; cr+=T*a*r_;cg+=T*a*g_;cb+=T*a*b_;T*=1-a
                        if T<.01: break
            O[v,u,0]=cr+T*R;O[v,u,1]=cg+T*G;O[v,u,2]=cb+T*B
    return O
s=np.array([-.62,-.42,.66]);s/=np.linalg.norm(s); O=np.clip(ren(W+OV,H,*s),0,1.05)
t=np.linspace(0,1,OV)[None,:,None];t=t*t*(3-2*t); P=O[:,:W].copy(); P[:,:OV]=O[:,:OV]*t+O[:,W:]*(1-t)
P=np.clip(P,0,1)**(1/1.12); cv2.imwrite('/home/claude/proto/mz/N3_sky.png',(P[...,::-1]*255+.5).astype('u1')); print('空',P.mean((0,1)))
