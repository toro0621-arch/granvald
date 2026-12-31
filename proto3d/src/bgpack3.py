"""mz/N3_*.png（mzlay3・mts3・sky3）→ battle2/bg3_*.webp・sky3.webp と meta.json の bg3。左右はそのままつながる（反転しない）"""
import json,os,sys,numpy as np,cv2
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
S='/home/claude/proto/mz/N3_'; O='/home/claude/granvald/proto3d/pages/e1map/battle2/'; SK=np.float32([197,212,226]); HZ=dict(a=0,b=.03,c=.08,d=.17,e=.27,f=0,g=0)
TOP=dict(a=.46,b=.48,c=.50,d=.50,e=.48,g=.262); WD=dict(g=6000,a=6000,b=6000,c=6000,d=5000,e=4600,f=4600); J=json.load(open(O+'meta.json')); M=J.get('bg',{})
def sv(p,n,q): Image.fromarray(np.clip(p+.5,0,255).astype('u1')).save(O+n,quality=q,method=6,alpha_quality=90); print(n,p.shape,os.path.getsize(O+n)//1024,'KB')
for k in (sys.argv[1] if len(sys.argv)>1 else 'gabcdef'):
    im=np.array(Image.open(S+k+'.png').convert('RGBA')).astype('f4'); R=im.shape[1]/4000; al=im[...,3]; yt=(1-TOP[k])*1000 if k!='f' else 70      # いちばん上の行の、画面での高さ
    c,a=im[...,:3],im[...,3:].copy()
    if k in 'abcd': a=np.clip((a-6)*255/249,0,255)
    if k=='g':
        w=im.shape[1]; x=np.arange(w); f=np.clip(np.minimum(x,w-1-x)/(420*R),0,1); f=(f*f*(3-2*f))[None,:,None]; c=c*f+np.roll(c,w//2,1)*(1-f)      # 左右の端は、まん中の絵へ溶かしてつなぐ
        yy=np.arange(c.shape[0])/R+yt-758; h=(.34*np.exp(-np.maximum(0,yy)/22))[:,None,None]; c=c*(1-h)+np.float32([150,170,140])*h; c=c*np.float32([1.12,1.08,1.02]); a[:]=255
        y0,y1=758,1000
    else:
        ys=np.where((a[...,0]>8).sum(1)>3)[0]; y0=int(np.floor(ys[0]/R+yt)); y1=int(np.ceil((ys[-1]+1)/R+yt))
        if k=='f': y1=min(y1,772)
    l=c.mean(2,keepdims=True); c=l+(c-l)*dict(f=1.0,g=.96).get(k,.90); c=c*(1-HZ[k])+SK*HZ[k]
    r0,r1=int(round((y0-yt)*R)),int(round((y1-yt)*R)); r0=max(0,r0); r1=min(im.shape[0],r1); c,a=c[r0:r1],a[r0:r1]; w=WD[k]; h=int(round((y1-y0)*w/4000))
    p=cv2.resize(np.dstack([c*a/255,a]),(w,h),interpolation=cv2.INTER_AREA); f=np.maximum(p[...,3:]/255,1/255); p=np.dstack([p[...,:3]/f,p[...,3:]]); n='ground' if k=='g' else k; sv(p[...,:3] if k=='g' else p,f'bg3_{n}.webp',82); M[n]=[y0,y1]; print(' ',M[n])
sv(np.array(Image.open(S+'sky.png').convert('RGB')).astype('f4'),'sky3.webp',86); J['bg']=M; json.dump(J,open(O+'meta.json','w'),separators=(',',':'))
