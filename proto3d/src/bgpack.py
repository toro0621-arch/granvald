"""mz/N_*.png → e2page/battle2/bg2_*.webp と meta.json の bg"""
import json,os,numpy as np,cv2
O='/home/claude/proto/e2page/battle2/'; M={}; HZ=dict(g=0,a=0,b=.05,c=.12,d=.22,e=.34,f=.60); SK=np.float32([206,214,222])
for k in 'gabcdef':
    im=cv2.imread(f'/home/claude/proto/mz/N_{k}.png',-1).astype('f4'); im=cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA); al=im[...,3]
    if k in 'abcd': al=np.clip((al-5)*255/250,0,255); im[...,3]=al
    ys=np.where((al>6).sum(1)>2)[0]; y0,y1=int(ys[0])//4*4,min(1000,int(ys[-1])+1); c=im[y0:y1,:,:3]; a=im[y0:y1,:,3:]
    m=HZ[k]
    if k=='g': yy=np.arange(y0,y1)-758.; m=(.40*np.exp(-np.maximum(0,yy-2)/26))[:,None,None]; a=np.full_like(a,255); c=c*np.float32([1.10,1.06,1.0])
    c=c*(1-m)+SK*m; h=round((y1-y0)*.75); p=np.dstack([c*a/255,a]); p=cv2.resize(p.astype('f4'),(3000,h),interpolation=cv2.INTER_AREA); f=np.maximum(p[...,3:]/255,1/255); q=np.clip(np.dstack([p[...,:3]/f,p[...,3:]]),0,255).astype('u1'); n='ground' if k=='g' else k
    from PIL import Image; Image.fromarray(q[...,:3] if k=='g' else q).save(O+f'bg2_{n}.webp',quality=80,method=6,alpha_quality=88); M[n]=[y0,y1]; print(n,q.shape,os.path.getsize(O+f'bg2_{n}.webp')//1024,'KB',M[n])
J=json.load(open(O+'meta.json')); J['bg']=M; json.dump(J,open(O+'meta.json','w'),separators=(',',':')); json.dump(M,open('/home/claude/proto/bt/bg.json','w'))
