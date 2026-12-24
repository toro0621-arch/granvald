import json,math,subprocess,random,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp
F=sp.run("fc-list :lang=ja file | grep -i bold | head -1 | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.strip()
G=cv2.cvtColor(np.array(Image.open('e2page/ground.webp').convert('RGB')),cv2.COLOR_RGB2BGR); Q=1.3927; Z=1.55; W,H=1080,560; TL=(6.2*math.sqrt(.5)*640/17.5/2*Q); SN=math.sin(math.radians(22)); P0=(2085,1122); N=6
def load(p): 
    im=cv2.imread(p,-1).astype(np.float32); f=np.clip((im.shape[1]-6-np.arange(im.shape[1]))/110,0,1); dk=(im[...,:3].max(2)<40)&(im[...,3]<215); im[...,3]=np.where(dk,im[...,3]*f,im[...,3]); im=im.astype(np.uint8); im=cv2.resize(im,None,fx=Q/2*Z,fy=Q/2*Z,interpolation=cv2.INTER_CUBIC if Q/2*Z>1 else cv2.INTER_AREA); return im
org=json.load(open('g3old/cal_r.json'))['org']; ox,oy=[q*640/17.5*Q/2*Z for q in org]
idle=load('wfn/cal_i1_00.png'); ro=[load(f'g3old/cal_r1_{i:02d}.png') for i in range(12)]; rn=[load(f'g3n/cal_r1_{i:02d}.png') for i in range(12)]
do=json.load(open('g3old/cal_r.json'))['dist']; dn=json.load(open('g3n/cal_r.json'))['dist']
def mk(fr,dd,per,cyc):
    def f(t):
        k=int(t/cyc*12+1e-6); d=(k//12+dd[k%12])*per; D=N/per*cyc
        return (idle,N,round(N/per*2),D) if d>=N else (fr[k%12],d,k//6,D)
    return f
R=[('前の走り',mk(ro,do,4/3,.667),1),('新しい走り（盾を前に、1歩で1マス）',mk(rn,dn,2,.84),1)]
ft=ImageFont.truetype(F,34)
def lab(s): im=Image.new('RGB',(W,60),(20,28,52)); ImageDraw.Draw(im).text((24,30),s,font=ft,fill='white',anchor='lm'); return np.array(im)[:,:,::-1]
L=[lab(r[0]) for r in R]; puff=np.zeros((128,128),np.float32); yy,xx=np.mgrid[0:128,0:128]; puff=np.clip(1-np.hypot(xx-64,yy-64)/64,0,1)**1.3
def dot(img,x,y,r,a):
    r=max(2,int(r)); p=cv2.resize(puff,(2*r,int(1.3*r)))*a; x=int(x-r); y=int(y-.65*r); h,w=p.shape
    if x<0 or y<0 or x+w>W or y+h>H: return
    s=img[y:y+h,x:x+w]; s[:]=(s*(1-p[...,None])+np.float32([128,165,190])*p[...,None]).astype(np.uint8)
FPS=48; T=7.4; ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{2*(H+60)} -r {FPS} -i - -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart'.split()+['カラドリウスの走り くらべ.mp4'],stdin=subprocess.PIPE)
st=[dict(k=-1,fx=[],sh=9.) for _ in R]; random.seed(2); shots=[]
for n in range(int(T*FPS)):
    t=max(0,n/FPS%3.7-.5); rows=[]
    for (nm,f,sh),s,l in zip(R,st,L):
        im,d,k,D=f(t); q=min(1,t/D)*N; cx=P0[0]+TL*q; cy=P0[1]+TL*SN*q-88
        if n/FPS%3.7<.5: im=idle; d=0; k=None
        s['sh']+=1/FPS; s['k']=-1 if n/FPS%3.7<.5 else s['k']
        if k is not None and k!=s['k'] and t<=D+.05:
            s['k']=k; s['sh']=0; 
            for _ in range(5 if sh else 3): s['fx'].append([P0[0]+TL*d+random.uniform(-22,34),P0[1]+TL*SN*d+random.uniform(-3,14),0,random.uniform(.35,.7),random.uniform(16,34)*(1.25 if sh else .8),random.uniform(-26,26)])
        jy=sh*5*math.exp(-s['sh']*13)*math.cos(s['sh']*62)
        M_=np.float32([[Z,0,W/2-cx*Z],[0,Z,H/2-cy*Z+jy]]); fr=cv2.warpAffine(G,M_,(W,H),flags=cv2.INTER_LINEAR)
        sx=W/2+(P0[0]+TL*d-cx)*Z; sy=H/2+(P0[1]+TL*SN*d-cy)*Z+jy
        M2=np.float32([[1,0,sx-ox],[0,1,sy-oy]]); sp_=cv2.warpAffine(im,M2,(W,H),flags=cv2.INTER_LINEAR); a=sp_[...,3:].astype(np.float32)/255; fr=(fr*(1-a)+sp_[...,:3]*a).astype(np.uint8)
        for p in s['fx']:
            p[2]+=1/FPS; e=p[2]/p[3]
            if e<1: dot(fr,W/2+(p[0]+p[5]*e-cx)*Z,H/2+(p[1]-10*e-cy)*Z+jy,p[4]*(.5+e),.55*(1-e))
        s['fx']=[p for p in s['fx'] if p[2]<p[3]]; rows+=[l,fr]
    o=np.vstack(rows); ff.stdin.write(o.tobytes())
    if n in (34,60,92,130): shots.append(cv2.resize(o,None,fx=.42,fy=.42))
ff.stdin.close(); ff.wait(); cv2.imwrite('z1.png',np.hstack(shots))
