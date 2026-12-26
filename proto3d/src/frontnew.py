import sys,os,time; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_hd,zekt_hd
W,H,smp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; only=sys.argv[5].split(',') if len(sys.argv)>5 else None
os.makedirs(out,exist_ok=True); reset(); MATS.clear(); PAD=int(os.environ.get('PAD','0'));cam=scene((W+2*PAD,H),20,0,smp); ZK=bool(only) and any(k[0] in 'zh' for k in only); HO=bool(only) and any(k[0]=='h' for k in only); import body; m=body.make('hound') if HO else body.make('zekt') if ZK else __import__('cal_up').make(); hd.lights(); I=dict(IDLE_Z if ZK else IDLE_C,kn=.25); C.scene.cycles.max_bounces=5
cam.data.type='PERSP';cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36.
def view(h,z,cz,d=13,x=0): cam.data.lens=36*d/h; cam.location=V((x*.4,-d,cz)); cam.rotation_euler=(V((x,0,z))-cam.location).to_track_quat('-Z','Y').to_euler()
w=lambda a,b,c,p:dict(wind=(a,b,c),ph=p)
# 構え：剣を顔の前に立て、横へ払って構える
g0=K(I,hd=(10,0,6),tr=(5,0,-12)); g1=K(I,hip=(0,0,5.3),tr=(2,0,-4),hd=(8,0,2),hR=(.42,1.75,1.75),eR=(1,-.2,-.4),wR=(-.05,.12,1),uR=(1,0,0),hL=(1.95,.6,.3),**w(.1,.5,.2,2.)); g2=K(g1,hd=(-3,0,2),**w(.1,.7,.2,3.)); g3=K(g2,hip=(0,.15,5.15),tr=(6,0,-20),hd=(-5,0,18),hR=(1.75,1.2,1.05),eR=(.8,-1,.1),wR=(.50,.25,.85),uR=(.6,.3,-.5),**w(-.2,1.1,.4,4.5))
# 締め：振り抜いた剣を払って構え直す
b0=K(I,tr=(8,0,16),hd=(4,0,-12),hL=(2.35,.6,-.45),hR=(2.3,1.1,1.9),eR=(.8,-.8,.3),wR=(.75,.35,.75),uR=(1,0,-.6),**w(.5,.8,.4,1.)); b1=K(b0,tr=(4,0,-14),hd=(6,0,10),hR=(2.7,.15,-.25),eR=(.7,-1,0),wR=(.75,.15,-.8),uR=(.8,0,.6),**w(-.6,.9,.6,3.)); b2=K(I,hL=(2.35,.6,-.45),tr=(0,0,-10),hd=(-6,0,8),hR=(2.35,.35,-.35),wR=(.62,.35,-.75),uR=(.8,.2,.6),**w(-.1,.55,.2,5.))
# 片膝：剣を地面に突いて体を支え、顔を上げる
k0=K(I,hip=(0,0,4.2),hr=(12,0,4),tr=(18,4,2),hd=(16,0,0),fR=(1.75,-1.6,.2,20,40),fL=(-1.55,1.3,0,24,0),hR=(1.0,1.9,.6),eR=(1,-.3,0),wR=(.1,.2,-1),uR=(1,0,0),hL=(2.1,.7,.0),**w(.1,.1,-.2,1.)); k1=K(k0,hip=(0,-.1,3.05),hr=(16,0,4),tr=(24,5,2),hd=(26,0,2),fR=(1.8,-1.9,.32,22,55),fL=(-1.6,1.55,0,24,0),hR=(.95,1.85,.55),**w(.05,.1,-.3,2.)); k2=K(k1,tr=(15,3,0),hd=(-10,0,4),**w(.1,.5,.0,4.)); 
S={'gd':(seq(g0,[(g1,3,'out'),(g2,1,'io'),(g3,3,'out')]),-24,(5.7,8.85,7.6)),
   'wn':([b0]+seq(b0,[(b1,3,'out'),(b2,3,'io')]),-22,(10.6,6.6,2.8)),
   'kn':([k0]+seq(k0,[(k1,3,'out'),(k2,3,'io')]),-26,(9.6,5.0,2.8)),
   'rf':([K(p,hL=(2.35,.2,.55),eL=(1,-.8,0),sn=(-1,.05,.1)) for p in seq(K(I,wp='rifle',hR=(1.3,1.2,.3),wR=(-.3,.8,-.6),uR=(0,.5,1)),[(AN['cal']['shot'][AN['cal']['shotMark']['aim']],5,'out')])],-13,(5.7,8.8,7.6))}
if ZK:
    IZ=K(I,wp='axe'); z0=K(IZ,tr=(9,0,-10),hd=(16,0,6),hR=(1.35,1.4,.2),eR=(1,-.5,.1),wR=(.45,.45,.75),uR=(1,.3,-.4),hL=(2.3,.2,.3),eL=(1,-.7,0),sn=(-1,.25,.1)); z1=K(z0,tr=(4,0,-4),hd=(-4,0,2),hR=(1.05,1.55,.75),wR=(.10,.25,.95),uR=(1,.35,-.1))
    y0=K(I,wp='rifle',tr=(8,0,-12),hd=(14,0,8),hR=(1.5,1.3,.1),wR=(-.3,.8,-.55),uR=(0,.5,1),hL=(2.2,.3,.2),eL=(1,-.7,0),sn=(-1,.2,.1)); y1=K(y0,tr=(3,0,-8),hd=(-3,0,4),hR=(1.45,1.5,1.0),wR=(-.55,.80,.05),uR=(0,.1,1))
    S={'za':([z0]+seq(z0,[(z1,4,'out')]),20,(5.2,8.55,7.6)),'zr':([y0]+seq(y0,[(y1,4,'out')]),20,(5.2,8.55,7.6))}
if HO:
    a0=K(IDLE_H,tr=(14,0,-22),hR=(2.5,.3,.7),eR=(.4,-1,0),hL=(2.7,.4,.2)); a1=K(a0,tr=(5,-3,-10),hR=(2.05,1.35,1.9),eR=(.9,-.7,-.9),hL=(2.8,.3,.2))
    b0_=K(IDLE_H,tr=(14,0,20),hL=(2.6,1.3,.3),hR=(2.8,.2,0)); b1_=K(b0_,tr=(5,2,8),hL=(2.0,2.15,1.75),eL=(1,-.7,-.6),hR=(2.9,.1,0))
    fa=[a0]+seq(a0,[(a1,4,'out')]); fb=[b0_]+seq(b0_,[(b1_,4,'out')])
    for i,p in enumerate(fa): p['spin']=.7*i
    S={'ha':(fa,16,(5.9,7.25,5.6)),'hr':(fb,-14,(5.9,7.25,5.6))}
from bpy_extras.object_utils import world_to_camera_view as w2c
t0=time.time(); n=0; eye={k:[] for k in S}
for k,(fr,yaw,v) in S.items():
    for i,p in enumerate(fr):
        if only and k not in only: continue
        if len(sys.argv)>6 and i!=len(fr)-1: continue
        view(*v,x=(-.35 if k!='kn' else -.2)); m.pose(p,yaw=yaw); ZK or plume(m,M.Rotation(math.radians(yaw),3,'Z')@V(p['wind']),p['ph']); C.view_layer.update(); q=w2c(C.scene,cam,m.out['head']@V((0,-.80,.215) if ZK else (0,-.75,.58))); eye[k].append([round(q.x,3),round(1-q.y,3)]);
        if HO: eye[k][-1]=sum([[round(z_.x,3),round(1-z_.y,3)] for z_ in[w2c(C.scene,cam,m.out['tor']@V((g*.56,-1.05,3.74))) for g in(-1,1)]],[])
        C.scene.render.filepath=f'{out}/{k}_{i:02d}.png'; bpy.ops.render.render(write_still=True); n+=1
json.dump(eye,open(f'{out}/eyeh.json' if HO else f'{out}/eyez.json' if ZK else f'{out}/eye.json','w')); print('done',n,time.time()-t0)
