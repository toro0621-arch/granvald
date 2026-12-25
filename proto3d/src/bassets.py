"""新しい戦闘画面の素材づくり：python bassets.py bg fx fig"""
import sys,os,json,re,math,numpy as np,cv2
from PIL import Image
O='e2page/battle2/'; os.makedirs(O,exist_ok=True)
src=open('mz5vid.py').read(); src=src[:src.index("ff=sp.Popen")].replace("glob.glob('mz4/*.png')","[]"); 
def save(a,p,q=80): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+p,'WEBP',quality=q,method=6,alpha_quality=85); print(p,a.shape,os.path.getsize(O+p)//1024,'KB')
S_=.75; SRC=os.environ.get('SRC','bt')
if 'bg' in sys.argv:
    M={}
    for k in('ground','a','b','c','d'):
        im=cv2.imread(f'mz/L_{k}.png',-1); al=im[...,3]; ys=np.where(al.max(1)>3)[0]; y0,y1=int(ys[0])//4*4,min(1000,int(ys[-1])+1); im=im[y0:y1].astype(np.float32); f=im[...,3:]/255; c=im[...,:3]
        m=dict(d=.42,c=.24,b=.08).get(k,0); c=c*(1-m)+np.float32([215,190,165])*m; p=np.dstack([c*f,im[...,3]]); h=round((y1-y0)*S_); p=cv2.resize(p,(3000,h),interpolation=cv2.INTER_AREA); f=np.maximum(p[...,3:]/255,1/255); q=np.dstack([(p[...,:3]/f)[...,::-1],p[...,3]]); save(q if k!='ground' else q,f'bg_{k}.webp',76); M[k]=[y0,y1]
    sk=cv2.imread('/home/claude/granvald/assets/bg/battle_plain.jpg'); sk=sk[:int(sk.shape[0]*.52)]; sk=cv2.GaussianBlur(cv2.resize(sk,(1125,615),interpolation=cv2.INTER_CUBIC),(0,0),.9); save(sk[...,::-1],'sky.webp',84); json.dump(M,open('bt/bg.json','w'))
if 'fx' in sys.argv:
    exec(src); N=160; at=np.zeros((N*6,N*10,4),np.float32)
    for r in range(4):
        for c in range(10): q,_=cloud(r*2+1,(c+.3)/10); q=cv2.resize(q,(N,N),interpolation=cv2.INTER_AREA); at[r*N:r*N+N,c*N:c*N+N]=np.dstack([q[...,2::-1],q[...,3]*255])
    for r in range(3):       # 煙：白・土・黒
        for c in range(3):
            q=np.clip((1-_r)*1.6+(NS[c*2]-.5)*1.4,0,1)*np.clip((1-_r)*3,0,1); sh=(.8+.35*np.clip(np.roll(NS[c*2],-14,0)-NS[c*2]+.5,0,1)); q=cv2.resize(q,(N,N)); sh=cv2.resize(sh.astype(np.float32),(N,N)); col=np.float32([[205,198,186],[190,164,124],[62,56,54]][r]); at[4*N:5*N,(r*3+c)*N:(r*3+c+1)*N]=np.dstack([sh[...,None]*col,q*255])
    save(at,'fx.webp',82)
    o=np.zeros((1000,800,3),np.float32); star(o,400,500,200,1.); o=o[500-380:500+380,20:780]; o=cv2.resize(o,(420,420),interpolation=cv2.INTER_AREA); save(o[...,::-1],'star.webp',86)
    # 剣の光の輪：黒地に描く（ゲームでは光として重ねる）
    s=open('mz5vid.py').read(); i=s.index("rs=np.random.default_rng(8)"); exec(s[i:s.index("TT=[1.5")]); TT=[1.5,1.9,2.3,2.7,3.1,3.5,3.9,4.6,5.3,6]
    fr=[(0,TT[k],1,0) for k in range(2,10)]+[(min(5.5,g*4.2),6,(1-g)**1.1,.06*g) for g in(.18,.36,.54,.72,.86)]
    for part in('back','front'):
        A=np.zeros((500*2,400*7,4),np.float32)
        for n,(ta,tb,a,gr) in enumerate(fr):
            w=[]
            for v in(0,255): o=np.full((H,W,3),v,np.float32); ringarc(o,ta,tb,a=a,part=part,grow=gr); w.append(np.clip(o,0,255))
            al=np.clip(1-(w[1]-w[0]).mean(2)/255,0,1); al=np.maximum(al,w[0].max(2)/255); c=np.clip(w[0]/np.maximum(al,1/255)[...,None],0,255); q=cv2.resize(np.dstack([c[...,::-1]*al[...,None],al*255]),(400,500),interpolation=cv2.INTER_AREA); f=np.maximum(q[...,3:]/255,1/255); q[...,:3]/=f; A[n//7*500:n//7*500+500,n%7*400:n%7*400+400]=q
        save(A,f'ring_{part}.webp',80)
if 'fig' in sys.argv:
    exec(src); G=dict(c_base=['talk','ev']+[f'y{i:02d}' for i in range(12)],c_gun=['talkg','aim','rec','front'],c_sword=['dash']+[f'w{i}' for i in range(5)]+[f'f{i}' for i in range(10)],g_base=['idle','ev','win']+[f'y{i:02d}' for i in range(12)],g_cannon=['talkg','k0','k1','k2','aim','rec','front'],g_walk=[f's{i:02d}' for i in range(20)],g_hammer=[f'w{i}' for i in range(4)]+[f'f{i}' for i in range(7)],h_base=['idle','ev']+[f'y{i:02d}' for i in range(12)],h_gun=['talkg','aim','rec','front'],h_drill=['dash0','dash1','dash2']+[f'w{i}' for i in range(4)]+[f'f{i}' for i in range(4)]+[f'gr{i}' for i in range(4)],c_cross=[f'g{i}' for i in range(9)]+['zan'],c_mg=['mtalk','maim','mrec','mfront'],c_basem=['mev']+[f'my{i:02d}' for i in range(12)],c_baseg=['gev']+[f'gy{i:02d}' for i in range(12)],z_basea=['aidle','aev']+[f'ay{i:02d}' for i in range(12)],z_base=['idle','ev']+[f'y{i:02d}' for i in range(12)],z_gun=['talkg','aim','rec','front'],z_axe=['dash','w1','w2','w3','w4']+[f'f{i}' for i in range(7)])
    G.update({'b'+k[1:]:v for k,v in list(G.items()) if k[0]=='z'}); G['t_all']=['talkg','aim','rec','front','ev','y0','y1','y2','y3']
    G.update(w_base=['idle','ev','win']+[f'y{i:02d}' for i in range(12)],w_gun=['talkg']+[f'{n}{k}' for n in('aim','rec','front') for k in range(3)],w_run=[f's{i:02d}' for i in range(20)],w_cleave=[f'w{i}' for i in range(4)]+[f'f{i}' for i in range(7)],w_fang=['low','leap','zan']+[f'g{i}' for i in range(7)],k_base=['idle','ev']+[f'y{i:02d}' for i in range(12)],k_gun=['talkg','k0','k1','k2','aim','rec','rec2','front'],k_basem=['mtalk','mev']+[f'my{i:02d}' for i in range(12)],k_mg=['maim','mrec','mfront'])
    ONLY=os.environ.get('ONLY','').split(',') if os.environ.get('ONLY') else None      # 例：ONLY=w,k（ほかの機体の絵は作り直さない）
    J=dict(wraywolf=json.load(open('bt/graywolf.json')),kannon={**json.load(open('bt/cannon.json')),**json.load(open('bt/cannon_mg.json'))},truck=json.load(open('bt/truck.json')),cal={**json.load(open('bt/cal.json')),**json.load(open('bt/cal_mg.json'))},zekt=json.load(open('bt/zekt.json')),hound=json.load(open('bt/hound.json')),golm=json.load(open('bt/golm.json'))); out={}; K=.8
    if ONLY: out=json.load(open(O+'meta.json'))['at']
    for g,ns in G.items():
        if ONLY and g[0] not in ONLY: continue
        P=[]; X=Y=R=0; WW=2400
        for n in ns:
            q=rd(f"{SRC}/{'z' if g[0]=='b' else g[0]}_{n}.png",g[0]=='z'); al=q[...,3]*255; q=np.dstack([q[...,2::-1]*q[...,3:],al]); q=cv2.resize(q,(640,800),interpolation=cv2.INTER_AREA); f=np.maximum(q[...,3:]/255,1/255); q[...,:3]/=f; m=q[...,3]>8; ys=np.where(m.any(1))[0]; xs=np.where(m.any(0))[0]; x0,x1,y0,y1=xs[0],xs[-1]+1,ys[0],ys[-1]+1; q=q[y0:y1,x0:x1]; h,w=q.shape[:2]
            if X+w>WW: X=0; Y+=R+2; R=0
            P.append((q,X,Y)); out[g[0]+'_'+n]=[g,int(X),int(Y),int(w),int(h),int(x0),int(y0)]; X+=w+2; R=max(R,h)
        A=np.zeros((Y+R,WW,4),np.float32)
        for q,x,y in P: A[y:y+q.shape[0],x:x+q.shape[1]]=q
        save(A,g+'.webp',82)
    pt={a[0]+'_'+n:{k:v[k] for k in('head','tip','base','chest')} for a,b in J.items() for n,v in b.items() if isinstance(v,dict)}
    YM=[0,0,0,1,1,1,1,2,2,2,3,3]
    for i,k in enumerate(YM):
        for d in(out,pt): d[f't_y{i:02d}']=d[f't_y{k}']
    pt.update({'b'+k[1:]:v for k,v in pt.items() if k[0]=='z'})
    json.dump(dict(at=out,pt=pt,bg=json.load(open('bt/bg.json')),WG=json.load(open('bt/walkg.json'))['d'],WW=json.load(open('bt/walkw.json'))['d'],R=json.load(open('bt/stagx.json'))),open(O+'meta.json','w'),separators=(',',':'))
