import sys,os; sys.path.insert(0,'/home/claude/granvald/tools'); from up import up; import cv2,numpy as np
R='/home/claude/granvald/'; from faces_all import F
rd=lambda f:cv2.imread(f)[...,::-1].copy()
J={}
SM={'bruno':(958,160,1062,281,170,250),'otto':(958,290,1062,404,300,378),'mattias':(1383,126,1510,253,130,215),'boltz':(856,642,972,770,645,745),'kasper':(1184,632,1342,824,640,755),'clara':(1351,628,1513,824,640,755)}
for n,p in F.items():
    if n=='ernst': continue
    if n in SM: x0,y0,x1,y1,ht,ch=SM[n]; J[n]=(p['s'],x0,y0,x1,y1); continue
    im=rd(f"{R}docs/ref/{p['s']}.png"); x0,x1=p['px']; x0-=2;x1+=2
    y0=p['ht']-8 if 'paint' in p else max(p['lim']+3,p['ht']-8)
    sub=im[p['ch']:, x0+20:x1-20].astype(int); b=np.median(sub[...,2]-sub[...,0],1); y1=p['ch']+int(np.argmax(b>70))-4
    y1=min(y1,int(y0+1.55*(p['ch']-p['ht'])))
    J[n]=(p['s'],x0,int(y0),x1,y1)
E='/mnt/user-data/uploads/3ae90c85-image.png'
for i,b in enumerate([(0,0,558,504),(535,0,1046,504),(1030,0,1536,504),(130,512,842,1024),(850,512,1536,1024)]): J[f'ernst{i}']=(E,)+b
for n,(s,x0,y0,x1,y1) in J.items():
    print(n,x0,y0,x1,y1,flush=True)
    if os.path.exists(f'up/{n}.png'): continue
    im=rd(s if s[0]=='/' else f'{R}docs/ref/{s}.png'); cv2.imwrite(f'up/{n}.png',up(im[y0:y1,x0:x1])[...,::-1])
B=dict(canal=.22,canal_dawn=.28,castle_night=.22,cell=.2,depot=.3,depot_night=.3,ford=.27,garden=.25,gate=.35,hall=.3,hangar=.25,hq=.17,konoe=.3,linde=.2,manor=.3,marshal=.25,pass_night=.3,records=.25,scribe=.28,slum=.35,warehouse=.28,wolfsgrube=.33); B['pass']=.3
for n,t in B.items():
    im=rd(f'{R}assets/bg/{n}.jpg'); h,w=im.shape[:2]; y=int(h*t); u=up(im[y:y+int(w*.73)]); u=cv2.resize(u,(1600,1168),interpolation=cv2.INTER_AREA); cv2.imwrite(f'out/bg_{n}.webp',u[...,::-1],[64,80]); print('bg',n,flush=True)
u=up(rd(R+'assets/bg/continent.jpg')); cv2.imwrite('out/bg_map.webp',cv2.resize(u,(1696,2528),interpolation=cv2.INTER_AREA)[...,::-1],[64,82]); print('ALL')
