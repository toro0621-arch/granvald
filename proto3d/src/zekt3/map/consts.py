"""手・銃・斧の、休みの姿勢での向き（骨組み用の定数）。1回だけ"""
import sys,os,pickle;sys.path.insert(0,'/home/claude/z/zk5');os.chdir('/home/claude/z/zk5')
from model import *
C_={}
for g,q in((-1,'R'),(1,'L')):
    E_=V((EL.x*-g,EL.y,EL.z));d=V((D_R.x*-g,D_R.y,D_R.z));out=V((g,0,0));fr=AR.axes(E_,E_+d,out,g)[2];O=E_+d*LH-fr*.063
    up=V((.45*g,-.89,0));up=(up-d*up.dot(d)).normalized();f=(d-up*.11).normalized();W=(up*.96+f*.28).normalized();B=W.cross(f);B=B if B.x*g>0 else -B;Gc=O+(f*85-B*57)*AR.HS;u=(up-f*up.dot(f)).normalized()
    C_[q]=dict(Gc=tuple(Gc),W=tuple(W),f=tuple(f),u=tuple(u),O=tuple(Gc-f*.835+u*.33))
C_['AXP']=tuple(AXP);C_['TOP']=AX.TOP;C_['HS']=AR.HS
pickle.dump(C_,open('/home/claude/z/zm/consts.pkl','wb'));print(C_)
