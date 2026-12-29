"""銃を下から支える「開いた左手」。にぎった手（m_hand_L2）の指の部品を、関節で回して開く → sp/b/ohand.bin（位置と向き。頂点の順は元のまま）"""
import geo;from geo import *
B0=np.array
A1,A2,A3=20,-4,38          # 指の付け根・中・先を開く角度
TH1,TH2=20,26              # 親指
src=open('/home/claude/z/zm/geo.py').read()
raw={}
# 生の頂点と、置き場所の行列も取り出す
ns={};exec(src.replace("v=acc(p['attributes']['POSITION'])@A.T+o;","r0=acc(p['attributes']['POSITION']);RAW[q['name']]=(r0,acc(p['attributes']['NORMAL']),A.copy(),o.copy());v=r0@A.T+o;").replace("def load():","RAW={}\ndef load():"),ns)
o,G=ns['load']();r0,n0,A,off=ns['RAW']['m_hand_L2'];v,t=o['m_hand_L2'][0]
Y=np.array([[1,0,0],[0,0,-1],[0,1,0.]])          # three → blender
C=pickle.load(open('consts.pkl','rb'))['L'];f=B0(C['f']);W=B0(C['W']);W/=np.linalg.norm(W);f=f-W*f.dot(W);f/=np.linalg.norm(f);Bk=np.cross(W,f);E=np.stack([W,f,Bk],1);Gc=B0(C['Gc'])
p=(v-Gc)@E;nb=(n0@A.T)@Y.T;nb/=np.linalg.norm(nb,axis=1)[:,None]+1e-9;nl=nb@E;n,l=comps(v,t)
def rot(a):a=np.radians(a);c,s=np.cos(a),np.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
# 開く向き：先（-z側）が +y（外）へ動く。x軸まわり
cen=np.array([p[l==i].mean(0) for i in range(n)]);lo=np.array([p[l==i].min(0) for i in range(n)]);hi=np.array([p[l==i].max(0) for i in range(n)])
P=p.copy();N=nl.copy();bands=[-.18,-.09,.035,.158];done=[]
for b in bands:
    I=[i for i in range(n) if abs(cen[i,0]-b)<.045 and cen[i,1]>-.06 and not(hi[i,2]-lo[i,2]<.045 and lo[i,2]>.09) and not(cen[i,0]>.17 and cen[i,1]<-.0)and hi[i,2]<.185]
    big=[i for i in I if (l==i).sum()>=300 and (hi-lo)[i,1]<.07 and (hi-lo)[i,2]<.07];big.sort(key=lambda i:-cen[i,2]);K,Pj,D=[cen[i] for i in big[:3]]
    for i in I:
        z=cen[i,2];lev=0 if i==big[0] else 1 if (z>Pj[2]+.012 and i!=big[1]) else 2 if (z>D[2]+.012 and i!=big[2]) else 3
        q=p[l==i];m=nl[l==i];
        if lev==3:q=(q-D)@rot(A3).T+D;m=m@rot(A3).T
        if lev>=2:q=(q-Pj)@rot(A2).T+Pj;m=m@rot(A2).T
        if lev>=1:q=(q-K)@rot(A1).T+K;m=m@rot(A1).T
        P[l==i]=q;N[l==i]=m;done.append((round(b,2),i,lev))
print(len(done),'関節',[np.round(cen[i],2).tolist() for i in big[:3]])
TJ=[i for i in range(n) if cen[i,0]>.15 and cen[i,1]<-.0 and cen[i,2]<.09 and lo[i,1]<-.0 and i not in[d[1] for d in done]];print('親指',[(i,cen[i].round(2).tolist()) for i in TJ])
b0=np.array([.19,-.19,.14]);t0=np.array([.2,-.11,-.11])
for i in TJ:
    q=p[l==i];m=nl[l==i]
    if cen[i,2]<-.105:q=(q-t0)@rot(-TH2).T+t0;m=m@rot(-TH2).T
    q=(q-b0)@rot(-TH1).T+b0;m=m@rot(-TH1).T;P[l==i]=q;N[l==i]=m
vb=P@E.T+Gc;v3=vb@Y;r1=(v3-(off@np.eye(3)))@np.linalg.inv(A).T
# off は three の座標のまま
n3=(N@E.T)@Y;s=np.cbrt(abs(np.linalg.det(A)));nr=n3@(A/s);nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-9
chk=(((p@E.T+Gc)@Y)-off)@np.linalg.inv(A).T;print('ずれ',np.abs(chk-r0).max(),len(r1))
np.concatenate([r0.min(0),r0.max(0),r1.ravel(),nr.ravel()]).astype(np.float32).tofile('sp/b/ohand.bin');np.savez('ohand.npz',P=P,E=E,Gc=Gc)
for b in bands:
    q=P[(abs(P[:,0]-b)<.03)&(P[:,2]<.05)&(P[:,1]>-.02)];print('指',b,'内側のy',[round(float(q[(q[:,2]>z)&(q[:,2]<z+.05)][:,1].min()),2) if len(q[(q[:,2]>z)&(q[:,2]<z+.05)]) else None for z in(0,-.05,-.1,-.15)])
q=P[(P[:,0]>.12)&(P[:,1]<-.02)];print('親指 内側y',[round(float(q[(q[:,2]>z)&(q[:,2]<z+.05)][:,1].max()),2) if len(q[(q[:,2]>z)&(q[:,2]<z+.05)]) else None for z in(.05,0,-.05,-.1,-.15)])
