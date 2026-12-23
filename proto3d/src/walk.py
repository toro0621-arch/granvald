import sys,os,time; sys.path.insert(0,'/home/claude/proto')
from anim import *
from bpy_extras.object_utils import world_to_camera_view as w2c
name=sys.argv[1]; res=int(sys.argv[2]); smp=int(sys.argv[3]); out=sys.argv[4]; pv=len(sys.argv)>5
os.makedirs(out,exist_ok=True); reset(); MATS.clear(); cam=scene((res,res),17.5,22,smp,(0,0,4.6)); catcher()
C.scene.cycles.max_bounces=2; C.scene.cycles.diffuse_bounces=1; C.scene.cycles.glossy_bounces=1
m=build_zekt() if name=='zekt' else build_cal(); I=IDLE_C if name=='cal' else IDLE_Z
def foot(q,side):
    q%=1
    if q<.5: t=q*2; return (side*1.0,1.55-3.1*t,0,10,-14*(1-t*6) if t<1/6 else (26*(t-.75)*4 if t>.75 else 0))
    t=(q-.5)*2; e=t*t*(3-2*t); return (side*1.0,-1.55+3.1*e,.95*math.sin(math.pi*t),10,26*(1-t)*1.2-14*t)
def wk(q):
    s=math.sin(2*math.pi*(q+.25)); b=math.cos(4*math.pi*(q-.25))    # s: 右足が前で +
    lift=lambda f:(f[0],f[1],f[2]+max(0,f[4])*.012,f[3],f[4])
    return dict(I,hip=(.16*math.cos(2*math.pi*(q-.25)),0,5.08+.13*b),hr=(5,2.2*math.cos(2*math.pi*(q-.25)),7*s),tr=(4,-1.5*math.cos(2*math.pi*(q-.25)),I['tr'][2]*.4-13*s),hd=(-5,0,6*s+3),
      fR=lift(foot(q,1)),fL=lift(foot(q+.5,-1)),
      hR=(I['hR'][0],I['hR'][1]-.75*s,I['hR'][2]+.12*b),hL=(I['hL'][0],I['hL'][1]+.4*s,I['hL'][2]+.1*b),ph=2*math.pi*q*2,wind=(0,.75+.2*b,.15))
jobs=[]
for d in range(8):
    if pv and d not in(1,3): continue
    if d%2: 
        for i in range(8): jobs.append((f'w{d}_{i:02d}',wk(i/8),d))
        if not pv: jobs+=[(f'i{d}_{i:02d}',AN[name]['idle'][i*2],d) for i in range(2)]
    elif not pv: jobs.append((f'i{d}_00',AN[name]['idle'][0],d))
t0=time.time()
for n,p,d in jobs:
    m.pose(p,yaw=45*d)
    if name=='cal': plume(m,M.Rotation(math.radians(45*d),3,'Z')@V(p['wind']),p['ph'])
    C.scene.render.filepath=f'{out}/{name}_{n}.png'; bpy.ops.render.render(write_still=True)
C.view_layer.update(); q=w2c(C.scene,cam,V((0,0,0))); json.dump({'org':[q.x*17.5,(1-q.y)*17.5]},open(f'{out}/{name}.json','w')); print('done',name,len(jobs),time.time()-t0)
