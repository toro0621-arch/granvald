import sys,os,time; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_hd,zekt_hd
hd.GAIN=1.55; cal_hd.TW=1.7
from bpy_extras.object_utils import world_to_camera_view as w2c
name=sys.argv[1]; res=int(sys.argv[2]); smp=int(sys.argv[3]); out=sys.argv[4]; pv=len(sys.argv)>5
os.makedirs(out,exist_ok=True); reset(); MATS.clear(); cam=scene((res,res),17.5,22,smp,(0,0,4.6)); catcher()
C.scene.cycles.max_bounces=2; C.scene.cycles.diffuse_bounces=1; C.scene.cycles.glossy_bounces=1
import body; m=__import__('cal_up').make() if name=='cal' else body.make(name)
for o_ in D.objects:
    for q_ in o_.modifiers:
        if q_.type=='SOLIDIFY': q_.thickness*=1.35
I=dict(cal=STAND_C,zekt=STAND_Z,hound=IDLE_H,golm=IDLE_G,truck=IDLE_C)[name]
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
WS=dict(hound=(1.05,1.45,.95),golm=(1.45,1.30,.75)).get(name)
if WS:
    foot0=foot
    def foot(q,side): f=foot0(q,side); return (side*WS[0],f[1]*WS[1]/1.55,f[2]*WS[2]/.95,14 if name=='golm' else 12,f[4]*(.75 if name=='golm' else 1))
    wk0=wk
    def wk(q):
        p=wk0(q); s=math.sin(2*math.pi*(q+.25)); c=math.cos(2*math.pi*(q-.25)); b=math.cos(4*math.pi*(q-.25))
        if name=='golm': p.update(hip=(.34*c,-.05,4.72+.13*b),hr=(4,4.5*c,8*s),tr=(9,-3.5*c,-15*s-4),hd=(-7,0,8*s+4),hR=(3.0,.75-.95*s,-.35+.12*b),hL=(2.9,.70+.95*s,-.15+.12*b))
        else: p.update(hip=(.20*c,0,4.80+.17*b),hr=(6,3*c,8*s),tr=(12+2*b,-2*c,-14*s),hR=(2.95,.35-.85*s,-.05+.12*b),hL=(2.75,.95+.75*s,.1+.1*b),spin=2*math.pi*q*2/3)
        return p
# ---- 歩き直し：足を内側に通し、つま先を前へ。着地する脚は伸ばし、すれちがいで腰が高くなる
GT=dict(cal=dict(w=.34,toe=3,hz=5.60,lift=.55,lean=3,arm=.8,sway=.13,tw=9),zekt=dict(w=.60,toe=6,hz=5.50,lift=.52,lean=4,arm=.6,sway=.20,tw=8),hound=dict(w=.78,toe=7,hz=5.32,lift=.60,lean=9,arm=.6,sway=.24,tw=8)).get(name)
if GT:
    def foot2(q,side):
        q%=1; g=GT
        if q<.5:
            t=q*2; pt=-17*(1-t/.18) if t<.18 else (34*((t-.70)/.30)**1.4 if t>.70 else 0)
            return (side*g['w'],1.55-3.1*t,max(0,pt)*.0125+max(0,-pt)*.006,g['toe'],pt)
        t=(q-.5)*2; e=t*t*(3-2*t); return (side*(g['w']+.05*math.sin(math.pi*t)),-1.55+3.1*e,.42*(1-t)**2+g['lift']*math.sin(math.pi*t)**1.2,g['toe'],34*(1-t)**1.5-17*t**2)
    def wk(q):
        g=GT; s=math.sin(2*math.pi*(q+.25)); c=math.cos(2*math.pi*(q-.25)); b=-math.cos(4*math.pi*q)
        return dict(I,kn=.02,hip=(g['sway']*c,.05,g['hz']+.10*b),hr=(g['lean'],-1.8*c,8*s),tr=(g['lean']*.5+(I['tr'][0] if name=='hound' else 0)*.5,1.4*c,I['tr'][2]*.25-g['tw']*1.7*s),hd=(-g['lean'],0,g['tw']*.8*s-I['tr'][2]*.2),
          fR=foot2(q,1),fL=foot2(q+.5,-1),hR=(I['hR'][0]-.1,I['hR'][1]-g['arm']*s-.1,I['hR'][2]),hL=(I['hL'][0]-.1,I['hL'][1]+g['arm']*.6*s,I['hL'][2]),ph=2*math.pi*q*2,wind=(0,.75+.2*b,.15),spin=2*math.pi*q*2/3)
def idle(i):
    if name in('cal','zekt'): return AN[name]['idle'][i*2]
    return dict(I,hip=(0,I['hip'][1],I['hip'][2]-(.09 if i else 0)),tr=(I['tr'][0]+(1.6 if i else 0),0,I['tr'][2]),spin=.5*i)
ON=[int(x) for x in os.environ.get('DIR','0,1,2,3,4,5,6,7').split(',')]; WO=os.environ.get('WONLY'); jobs=[]
for d in range(8):
    if pv and d not in(1,3): continue
    if d%2: 
        for i in range(8): jobs.append((f'w{d}_{i:02d}',wk(i/8),d))
        if not pv: jobs+=[(f'i{d}_{i:02d}',idle(i),d) for i in range(2)]
    elif not pv: jobs.append((f'i{d}_00',idle(0),d))
t0=time.time()
for n,p,d in jobs:
    if d not in ON or (WO and n[0]!='w') or (os.environ.get('IONLY') and n[0]!='i'): continue
    if name=='truck':
        f=int(n[3:]) if n[0]=='w' else 0; mv=n[0]=='w'; pose_truck(m,45*d,roll=f/8*2*math.pi/3 if mv else 0,bob=(.05*math.sin(f*math.pi/2) if mv else -.03*f if n.endswith('01') else 0),pitch=(1.0*math.sin(f*math.pi/4) if mv else 0))
    else: m.pose(p,yaw=45*d)
    if name=='cal': plume(m,M.Rotation(math.radians(45*d),3,'Z')@V(p['wind']),p['ph'])
    C.scene.render.filepath=f'{out}/{name}_{n}.png'; bpy.ops.render.render(write_still=True)
C.view_layer.update(); q=w2c(C.scene,cam,V((0,0,0))); json.dump({'org':[q.x*17.5,(1-q.y)*17.5]},open(f'{out}/{name}.json','w')); print('done',name,len(jobs),time.time()-t0)
