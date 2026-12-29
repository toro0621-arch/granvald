"""シュッツェの手（だらんと下げた形）の指を関節で回して、にぎる形・支える形を作る。拳銃も、腰の入れ物の部品から取り出す → sp/schutze/hands.bin / hands.json"""
import json,math,sys,numpy as np
sys.path.insert(0,'/home/claude/z/ub');src=open('/home/claude/z/ub/sgeo.py').read();ns={}
exec(src.replace("v=acc(p['attributes']['POSITION'])@A.T+o;","r0=acc(p['attributes']['POSITION']);RAW[q['name']]=(r0,acc(p['attributes']['NORMAL']),A.copy(),o.copy());v=r0@A.T+o;").replace("def load():","RAW={}\ndef load():"),ns)
o,G=ns['load']();RAW=ns['RAW'];comps=ns['comps'];Y=np.array([[1,0,0],[0,0,-1],[0,1,0.]]);A_=np.array
h=open('/home/claude/granvald/proto3d/src/schutze3/hand.py').read();N={'math':math};i=h.index('HS=.0030');j=h.index('def hand(');exec(h[i:j],N);HS,KN,LN,WD,SP,SHAPE=[N[k] for k in('HS','KN','LN','WD','SP','SHAPE')]
SHAPE['met']=(((38,34,20),(80,40,58),(82,40,58),(80,42,56)),((72,44,-44),(76,62,-84),(64,94,-108)))      # 人さし指は引き金へ
SHAPE['sup']=(((40,44,30),(42,46,32),(44,48,34),(46,48,34)),((74,58,-34),(84,84,-60),(82,112,-84)))      # 銃を下から支える
nm=lambda v:v/np.linalg.norm(v)
def axes(side):
    U=nm(A_([-.30,-.10,-1]));W=nm(A_([.10,-1,.05]));B=nm(A_([-1,-.10,0]));Uo=U;Bo=nm(B-U*B.dot(U));U=nm(U-W*U.dot(W));B=nm(B-W*B.dot(W)-U*B.dot(U));Gc=(Uo*80-Bo*62)*HS;O=Gc-(U*85+B*-57)*HS
    if side=='L':m=A_([-1,1,1]);return W*m,U*m,B*m,O*m
    return W,U,B,O
def segs(shape,side):
    W,U,B,O=axes(side);P=lambda w,u,b:O+(W*w+U*u+B*b)*HS;L_=[];fi,th=SHAPE[shape];sg=1 if side=='R' else -1
    def add(a,d,up,L,w):L_.append((a,np.stack([np.cross(d,up)*sg,d,up],1),L,w))
    for k,l,w,cv in zip(KN,LN,WD,fi):
        a=P(*k);t=0
        for L,c in zip(l,cv):t+=math.radians(c);d=U*math.cos(t)-B*math.sin(t);up=U*math.sin(t)+B*math.cos(t);add(a,d,up,L,w);a=a+d*L*HS
    A,J1,J2,TP=[P(*q) for q in((48,16,-18),)+th];d=nm(J1-A);up=W*.8+B*.3;up=nm(up-d*up.dot(d));add(A,d,up,np.linalg.norm(J1-A)/HS,17)
    for a,b in((J1,J2),(J2,TP)):d=nm(b-a);u2=nm(up-d*up.dot(d));add(a,d,u2,np.linalg.norm(b-a)/HS,14.5)
    return L_
out={};blob=[]
def put(name,arr):out[name]=[sum(len(b) for b in blob),len(arr)];blob.append(arr.astype(np.float32).tobytes())
for side in 'RL':
    r0,n0,A,off=RAW['m_hand_'+side];v,t=o['m_hand_'+side][0];n,l=comps(v,t);q_=next(k for k in G['nodes'] if k.get('name')=='hand_'+side)
    # 手首の関節を原点に
    def world(name):
        par={c:i for i,k in enumerate(G['nodes']) for c in k.get('children',[])};i=next(i for i,k in enumerate(G['nodes']) if k.get('name')==name);p=np.zeros(3)
        while i is not None:p+=A_(G['nodes'][i].get('translation',[0,0,0]));i=par.get(i)
        return p
    J=world('hand_'+side)@Y.T;p=v-J;nb=(n0@A.T)@Y.T;nb/=np.linalg.norm(nb,axis=1)[:,None]+1e-9;R=segs('hang',side);asg={}
    for c in range(n):
        q=p[l==c]
        for k,(a,F,L,w) in enumerate(R):
            z=(q-a)@F/HS;lo,hi=z.min(0),z.max(0);m=5
            if lo[0]>-w*1.1-m and hi[0]<w*1.1+m and lo[1]>-12-m and hi[1]<L*1.03+m+3 and lo[2]>-17 and hi[2]<21:
                s=abs((lo[1]+hi[1])/2-L/2)/L
                if c not in asg or s<asg[c][1]:asg[c]=(k,s)
    cnt=[sum(1 for v_ in asg.values() if v_[0]==k) for k in range(len(R))];print(side,'部品',n,'指に入れた',len(asg),cnt)
    for sh in('met','sup'):
        S=segs(sh,side);P=p.copy();M=nb.copy()
        for c,(k,_) in asg.items():a0,F0,_,_=R[k];a1,F1,_,_=S[k];Q=F1@F0.T;I=l==c;P[I]=(p[I]-a0)@Q.T+a1;M[I]=nb[I]@Q.T
        put(f'{sh}_{side}',np.concatenate([(P@Y).ravel(),(M@Y).ravel()]))
# 拳銃
b=open('/home/claude/granvald/proto3d/src/schutze3/body.py').read();FS=.0108;G0Y=702;Q=lambda u,x,y:A_([u*FS,-(x-520)*FS,(G0Y-y)*FS]);bx=lambda X:520+((X/3.5+70)-514)*.81;by=lambda Y_:353+(Y_/3.5+155-383.6)*.81;SB=.81/3.5;B=lambda U,X,Y_:Q(U*SB,bx(X),by(Y_));UU=lambda y:364+(y-775)*.195
v,t=o['m_hol_R'][0];n,l=comps(v,t);i=b.index("S2([(1690,762)");j=b.index("S2([(1602,962)",i);import re
cent=[]
exec('for _ in(1,):\n  '+'\n  '.join(x.strip() if not x.strip().startswith('for') else x.strip() for x in b[i:j].strip().split('\n')).replace('S2(','S3('),dict(S3=lambda L,m,z,**k:cent.append(np.mean([B(-(UU(y)+s*z),x,y) for x,y in L for s in(-1,1)],0)),range=range))
lo=A_([[v[l==c].min(0),v[l==c].max(0)] for c in range(n)]);cc=lo.mean(1);g=lambda P_:np.mean([P_.min(0),P_.max(0)],0);print('入れ物の部品',n,'拳銃の部品',len(cent))
sl=[B(-(UU(y)+s*24),x,y) for x,y in [(1690,762),(1722,766),(1776,806),(1768,980),(1692,980)] for s in(-1,1)];lo_,hi_=np.min([B(-(UU(y)+s*26),x,y) for y in(752,984) for x in(1540,1782) for s in(-1,1)],0)-.012,np.max([B(-(UU(y)+s*26),x,y) for y in(752,984) for x in(1540,1782) for s in(-1,1)],0)+.012
sel=[c for c in range(n) if (lo[c,0]>=lo_).all() and (lo[c,1]<=hi_).all()];print('拳銃に入れた',len(sel),[cc[c].round(2).tolist() for c in sel])
F_=np.isin(l[t[:,0]],sel);I1=t[F_].ravel();I0=t[~F_].ravel();out['pist_idx']=[len(I1),len(I0)]
put('pi',I1.astype(np.float32));put('ho',I0.astype(np.float32))
J=world('hol_R')@Y.T;bar=nm(B(-UU(980),1734,980)-B(-UU(766),1734,766));grip=(B(-UU(822),1620,822));up=A_([0,-1,0.]);up=nm(up-bar*up.dot(bar))
gb,gt=B(-UU(803),1556,803),B(-UU(842),1690,842);out['pist']=dict(ax=nm(gt-gb).tolist(),bar=bar.tolist(),up=up.tolist(),grip=(grip-J).tolist(),muz=(B(-UU(980),1740,980)-J).tolist());print(out['pist'])
W,U,B_,O=axes('R');out['R']=dict(W=W.tolist(),U=U.tolist(),B=B_.tolist(),O=O.tolist());W,U,B_,O=axes('L');out['L']=dict(W=W.tolist(),U=U.tolist(),B=B_.tolist(),O=O.tolist())
# 狙撃銃の向きと、にぎる所
m_,b0=Q(-83,437,52),Q(4,415,455);Wg=nm(m_-b0);SG=.23*FS;Og=m_-Wg*(1835-900)*SG;Up=nm(A_([.90,.44,0])-Wg*A_([.90,.44,0]).dot(Wg));Rt=np.cross(Wg,Up);Jg=world('gun')@Y.T
pt=lambda x,y,z=0:(Og+(Wg*(x-900)+Up*(218-y)+Rt*z)*SG-Jg).tolist()
gv=o['m_gun'][0][0]-Jg;print('銃の長さ',((gv@Wg).max()-(gv@Wg).min()).round(2),'銃口',np.dot(pt(1834,218),Wg).round(2),(gv@Wg).max().round(2))
out['gun']=dict(W=Wg.tolist(),Up=Up.tolist(),Rt=Rt.tolist(),grip=pt(478,385),gtop=pt(505,300),gbot=pt(456,467),fore=pt(1060,284),muz=pt(1834,218),scope=pt(470,98),butt=pt(44,300),mag=pt(740,300),eject=pt(700,215,30))
open('/home/claude/z/ub/sp/schutze/hands.bin','wb').write(b''.join(blob));json.dump(out,open('/home/claude/z/ub/sp/schutze/hands.json','w'))
