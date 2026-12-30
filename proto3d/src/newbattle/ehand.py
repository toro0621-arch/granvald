"""エーレの手（剣をにぎる形・盾の取っ手をにぎる形）の指を関節で回して、銃のグリップをにぎる形 met・銃を下から支える形 sup を作る → sp/ehre/hands.bin / hands.json"""
import json,math,numpy as np
src=open('/home/claude/z/ub/sgeo.py').read().replace('pages/zektschutze/zektschutze.glb','pages/zektehre/zektehre.glb');ns={}
exec(src.replace("v=acc(p['attributes']['POSITION'])@A.T+o;","r0=acc(p['attributes']['POSITION']);RAW[q['name']]=(r0,acc(p['attributes']['NORMAL']),A.copy(),o.copy());v=r0@A.T+o;").replace("def load():","RAW={}\ndef load():"),ns)
o,G=ns['load']();RAW=ns['RAW'];comps=ns['comps'];Y=np.array([[1,0,0],[0,0,-1],[0,1,0.]]);A_=np.array;nm=lambda v:v/np.linalg.norm(v)
h=open('/home/claude/granvald/proto3d/src/zekte3/hand.py').read();N={'math':math};exec(h[h.index('HS=.0030'):h.index('def hand(')],N);HS,KN,LN,WD,SP,SHAPE=[N[k] for k in('HS','KN','LN','WD','SP','SHAPE')]
SHAPE['met']=(((38,34,20),(80,40,58),(82,40,58),(80,42,56)),((72,44,-44),(76,62,-84),(64,94,-108)));SHAPE['sup']=(((40,44,30),(42,46,32),(44,48,34),(46,48,34)),((74,58,-34),(84,84,-60),(82,112,-84)))
SW=nm(A_([.2711,-.7600,-.5907]))      # 剣の軸（kn_solve の SAX）
def axes(side):
    if side=='R':U=nm(A_([-.10,.06,-1]));U=nm(U-SW*U.dot(SW));a=math.radians(13);W=nm(SW*math.cos(a)-U*math.sin(a));Uh=nm(U*math.cos(a)+SW*math.sin(a));B=nm(A_([-1,-.18,0]))
    else:W=nm(A_([-.27,-.955,0]));Uh=nm(A_([.05,-.03,-1]));B=nm(A_([.955,-.27,0]))
    U=nm(Uh-W*Uh.dot(W));B=nm(B-W*B.dot(W)-U*B.dot(U));return W,U,B,U*6*HS
def segs(shape,side):
    W,U,B,O=axes(side);P=lambda w,u,b:O+(W*w+U*u+B*b)*HS;L_=[];fi,th=SHAPE[shape]
    def add(a,d,up,L,w):L_.append((a,np.stack([np.cross(d,up),d,up],1),L,w))
    for k,l,w,cv in zip(KN,LN,WD,fi):
        a=P(*k);t=0
        for L,c in zip(l,cv):t+=math.radians(c);d=U*math.cos(t)-B*math.sin(t);up=U*math.sin(t)+B*math.cos(t);add(a,d,up,L,w);a=a+d*L*HS
    A,J1,J2,TP=[P(*q) for q in((48,16,-18),)+th];d=nm(J1-A);up=W*.8+B*.3;up=nm(up-d*up.dot(d));add(A,d,up,np.linalg.norm(J1-A)/HS,17)
    for a,b in((J1,J2),(J2,TP)):d=nm(b-a);u2=nm(up-d*up.dot(d));add(a,d,u2,np.linalg.norm(b-a)/HS,14.5)
    return L_
out={};blob=[]
def put(name,arr):out[name]=[sum(len(b) for b in blob),len(arr)];blob.append(arr.astype(np.float32).tobytes())
def world(name):
    par={c:i for i,k in enumerate(G['nodes']) for c in k.get('children',[])};i=next(i for i,k in enumerate(G['nodes']) if k.get('name')==name);p=np.zeros(3)
    while i is not None:p+=A_(G['nodes'][i].get('translation',[0,0,0]));i=par.get(i)
    return p
for side in 'RL':
    r0,n0,A,off=RAW['m_hand_'+side];v,t=o['m_hand_'+side][0];n,l=comps(v,t);J=world('hand_'+side)@Y.T;p=v-J;nb=(n0@A.T)@Y.T;nb/=np.linalg.norm(nb,axis=1)[:,None]+1e-9;R=segs('grip',side);asg={}
    for c in range(n):
        q=p[l==c]
        for k,(a,F,L,w) in enumerate(R):
            z=(q-a)@F/HS;lo,hi=z.min(0),z.max(0);m=5
            if lo[0]>-w*1.1-m and hi[0]<w*1.1+m and lo[1]>-12-m and hi[1]<L*1.03+m+3 and lo[2]>-17 and hi[2]<21:
                s=abs((lo[1]+hi[1])/2-L/2)/L
                if c not in asg or s<asg[c][1]:asg[c]=(k,s)
    print(side,'部品',n,'指',[sum(1 for v_ in asg.values() if v_[0]==k) for k in range(len(R))])
    S=segs(dict(R='met',L='sup')[side],side);P=p.copy();M=nb.copy()
    for c,(k,_) in asg.items():a0,F0,_,_=R[k];a1,F1,_,_=S[k];Q=F1@F0.T;I=l==c;P[I]=(p[I]-a0)@Q.T+a1;M[I]=nb[I]@Q.T
    put('g_'+side,np.concatenate([(P@Y).ravel(),(M@Y).ravel()]));W,U,B,O=axes(side);out[side]=dict(W=W.tolist(),U=U.tolist(),B=B.tolist(),O=O.tolist())
open('/home/claude/z/ub/sp/ehre/hands.bin','wb').write(b''.join(blob));json.dump(out,open('/home/claude/z/ub/sp/ehre/hands.json','w'))
