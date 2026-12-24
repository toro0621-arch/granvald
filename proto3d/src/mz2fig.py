"""戦闘アニメ用の絵：カットごとにカメラを変えて描く。python mz2fig.py cal|zekt 幅 サンプル 出力 [名前,...]"""
import sys,json,os; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_up,body
from bpy_extras.object_utils import world_to_camera_view as w2c
who,Wd,smp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; ONLY=sys.argv[5].split(',') if len(sys.argv)>5 else None; os.makedirs(out,exist_ok=True)
# カメラ：d=距離（近いほどパースが強い）、z=高さ、t=見る高さ、h=映る高さ、x=横のずれ
SIDE=dict(d=26,z=2.6,h=15.5,shift=4.0); T=lambda *a:tuple(a)
IC=dict(STAND_C,kn=.10); IZ=dict(STAND_Z,kn=.10)
SH=dict(hL=T(2.3,-.3,1.0),eL=T(1,-.6,0),sn=T(-1,.1,.25))
def SW(h,w,u,**k): return dict(hR=h,wR=w,uR=u,**k)
sw=[SW(T(1.7,-.5,4.3),T(.55,-.85,.55),T(0,.5,1),tr=T(-10,0,-34),hd=T(4,0,30)),
    SW(T(1.35,.7,4.7),T(.35,-.05,1),T(0,1,0),tr=T(-4,0,-22),hd=T(0,0,18)),
    SW(T(.85,2.2,3.9),T(.12,.75,.80),T(-.5,.6,-.6),tr=T(6,0,-6),hd=T(-6,0,4)),
    SW(T(.25,2.85,2.6),T(-.10,1,.12),T(-.7,.1,-.8),tr=T(13,0,8),hd=T(-10,0,-8)),
    SW(T(-.45,2.45,1.35),T(-.55,.85,-.40),T(-.6,-.3,-.7),tr=T(18,0,22),hd=T(-14,0,-20)),
    SW(T(-1.15,1.65,.45),T(-1,.25,-.45),T(-.3,-.6,-.6),tr=T(20,0,34),hd=T(-16,0,-32)),
    SW(T(-1.35,1.1,.15),T(-.85,-.55,-.30),T(0,-.6,-.8),tr=T(20,0,40),hd=T(-16,0,-37))]
LG=dict(hip=T(0,.9,4.7),hr=T(12,0,0),fR=T(1.05,2.1,0,6,0),fL=T(-1.2,-1.8,.12,24,24),wind=T(0,1.4,.4))
def swing(t,**k):   # t：0〜6
    i=min(5,int(t)); return dict(mix(dict(IC,**SH,**LG,**sw[i]),dict(IC,**SH,**LG,**sw[i+1]),t-i),**k)
CH=dict(hL=T(2.35,1.35,.95),eL=T(1,-.4,-.4),sn=T(-.75,1,.22))
dash=dict(IC,**CH,hip=T(0,.6,4.7),hr=T(20,0,4),tr=T(12,0,-20),hd=T(-28,0,20),fR=T(.8,2.2,.55,6,-16),fL=T(-.9,-2.3,.6,8,52),hR=T(2.9,-.3,1.3),eR=T(.5,-1,.3),wR=T(.95,-.45,.38),uR=T(.3,.2,1),wind=T(0,2.,.4),ph=2.)
leap=dict(IC,**SH,**sw[0],hip=T(0,.3,6.6),hr=T(4,0,-8),fR=T(1.1,.7,2.3,10,18),fL=T(-1.2,-1.3,1.5,12,48),wind=T(0,.3,-.9),ph=1.); leap['hR']=T(2.1,.5,4.3); leap['wR']=T(.60,-.12,1); leap['tr']=T(2,0,-26); leap['hd']=T(6,0,22); leap['uR']=T(-1,0,.4)
AR=dict(hR=T(1.02,3.0,1.75),eR=T(1,-.6,-.2),wR=T(-.04,1,.0),uR=T(0,0,1),hL=T(2.55,.15,-.35),eL=T(1,-.6,0),sn=T(-.80,.62,.02),wp='rifle')
aim=dict(IC,**AR,hip=T(0,-.1,5.15),hr=T(3,0,-6),tr=T(5,0,-6),hd=T(-4,0,8),fR=T(1.5,-1.3,0,40,0),fL=T(-1.35,1.3,0,6,0)); rec=dict(aim,hip=T(0,-.45,5.05),hr=T(-4,0,-8),tr=T(1,0,-12),hR=T(1.10,2.60,1.95),wR=T(0,1,.10),wind=T(0,-.6,.3))
FIG={}
def add(n,p,yaw,cam=SIDE,sc=1.,at=(0,0,0)): FIG[n]=dict(p=p,yaw=yaw,cam=cam,sc=sc,at=at)
if who=='cal':
    GC=dict(d=15,z=3.6,h=15.4,t=6.0,x=-2.5)
    add('talk',IC,-34); add('aim',aim,-36,GC); add('front',dict(aim,hd=T(-3,0,4),hL=T(2.7,.5,.1),wR=T(-.17,1,-.03),hR=T(1.15,2.9,1.55),sn=T(-1,.45,.02)),1,dict(d=12.5,z=8.6,h=10.2,t=7.0,x=-.25));  add('rec',rec,-36,GC)
    add('dash',dash,-30,dict(d=11.5,z=3.2,h=15,t=5.4,x=-.5),1.35); add('leap',leap,-24,dict(d=16,z=6.5,h=17,t=8.0,x=-.4),1.35)
    FC=dict(d=11.5,z=4.8,h=14.6,t=6.3,x=.2)
    for i,t in enumerate((0,.9,1.7,2.3,2.9,3.6,4.4,5.2,6)): add(f'f{i}',swing(t),-14,FC,1.32)
    for i,t in enumerate((3.6,4.6,6)): add(f's{i}',swing(t),-66,SIDE,1.32)
    add('end',dict(IC,**SH,**LG,**dict(sw[6],hR=T(3.1,.7,.7),eR=T(.6,-1,0),wR=T(1,.12,-.12),uR=T(.3,.2,.9),tr=T(6,0,-8),hd=T(-6,0,4)),ph=3.),-52,SIDE,1.32)
else:
    # よろけ：足は地面に着けたまま体だけ飛ばされ、1歩、2歩と下がって踏みとどまる。[秒, 体の位置, 右足y,z, 左足y,z, 腰の高さ, 腰の傾き, 胸の傾き, 頭, ひねり, 腕の開き]
    KEY=[(0,0,-.55,0,.85,0,5.42,1,1,3,0,0),(.07,-.55,-.55,0,.85,0,5.30,-10,-20,-24,16,.8),(.17,-1.6,-.55,0,.40,.75,5.35,-15,-23,-20,24,1.),(.29,-2.7,-.55,.10,-2.3,.55,5.05,-11,-15,-6,12,.9),(.38,-3.3,-.70,.35,-3.6,0,4.75,-5,-6,4,0,.7),
         (.52,-4.2,-3.4,.85,-3.6,0,4.95,-3,-8,2,-12,.7),(.66,-4.9,-6.0,.0,-3.6,0,4.45,5,8,14,-14,.5),(.80,-5.15,-6.2,0,-3.6,0,4.12,13,17,18,-8,.3),(1.0,-5.1,-6.2,0,-3.6,0,4.25,13,15,8,-2,.12),(1.3,-4.95,-6.2,0,-3.6,0,4.65,8,9,-8,0,.0)]
    def stag(t):
        n=len(KEY); i=max(0,min(n-2,sum(k[0]<=t for k in KEY)-1)); a,b=KEY[i],KEY[i+1]; q=max(0,min(1,(t-a[0])/(b[0]-a[0]))); v=[]
        for c in range(1,12):
            sl=lambda j:0 if j in(0,n-1) else (KEY[j+1][c]-KEY[j-1][c])/(KEY[j+1][0]-KEY[j-1][0])*.8
            h=b[0]-a[0]; v.append(a[c]*(2*q**3-3*q*q+1)+h*sl(i)*(q**3-2*q*q+q)+b[c]*(3*q*q-2*q**3)+h*sl(i+1)*(q**3-q*q))
        r,ry,rz,ly,lz,hz,hp,tp,hdp,tw,ar=v; ar=max(0,ar)
        return dict(IZ,kn=.12,hip=T(0,0,hz),hr=T(hp,0,tw*.35),tr=T(tp,tw*.25,tw),hd=T(hdp,0,-tw*.6),fR=T(1.45,ry-r,max(0,rz),24,14*rz-6*(rz>.3)),fL=T(-1.6,ly-r,max(0,lz),14,-16*(lz>.3)+10*lz),
          hR=T(2.45+.55*ar,.75-.5*ar,.1+2.1*ar),eR=T(.7,-1,-.1),wR=T(.35+.5*ar,.75-.3*ar,-.55+.9*ar),uR=T(.2,.3,.9),hL=T(2.4+.6*ar,.75-.7*ar,.2+1.3*ar),eL=T(1,-.8,0),sn=T(-1,.35-.5*ar,.05+.2*ar),wind=T(0,0,0)),r
    add('idle',dict(IZ,hR=T(2.0,1.35,.55),wR=T(-.15,1,-.25),uR=T(0,.3,1)),52); R={}
    for i in range(20): p,r=stag(i/15); add(f'y{i:02d}',p,52); R[i]=r
    json.dump(R,open(f'{out}/stag.json','w'))
reset(); MATS.clear(); cam=scene((Wd,Wd*5//4),20,0,smp); m=cal_up.make() if who=='cal' else body.make('zekt'); hd.lights(); C.scene.cycles.max_bounces=5; catcher(); cam.data.type='PERSP'
def setup(f):
    c=f['cam']; cam.data.lens=36*c['d']/c['h']; x=c.get('x',0); cam.location=(x,-c['d'],c['z']); cam.data.shift_y=c.get('shift',0)/c['h']; cam.rotation_euler=(V((x,0,c.get('t',c['z'])))-V(cam.location)).to_track_quat('-Z','Y').to_euler(); C.view_layer.update()
def put(p,yaw,sc):
    o=m.pose(p,yaw=yaw)
    if who=='cal': plume(m,M.Rotation(math.radians(yaw),3,'Z')@V(p['wind']),p['ph']); S_=M.Diagonal((1+(sc-1)*.7,1+(sc-1)*.7,sc,1)); e=m.b['sword']; e.matrix_world=e.matrix_world@S_
    C.view_layer.update(); w=p['wp']; h=(m.b[w].matrix_world if w in m.b else o['hnR']); pr=lambda v:[round((q:=w2c(C.scene,cam,v)).x,4),round(1-q.y,4)]
    return dict(tip=pr(h@V(m.tip[w])),base=pr(h@V(m.base[w])),chest=pr(o['tor']@V((0,-.9,1.5))),noz=[pr(o['tor']@V(n)) for n in m.noz])
MT={}
for n,f in FIG.items(): setup(f); MT[n]=put(f['p'],f['yaw'],f['sc'])
if who=='cal':     # 剣の通り道（本当の刃の位置）を細かく記録する
    for k,y,c in(('trail',-14,FIG['f0']),('trail_s',-66,FIG['s0'])): setup(c); MT[k]=[put(swing(i/8),y,1.32) for i in range(49)]
json.dump(MT,open(f'{out}/{who}.json','w'))
for n,f in FIG.items():
    if ONLY and n not in ONLY: continue
    setup(f); put(f['p'],f['yaw'],f['sc']); C.scene.render.filepath=f'/home/claude/proto/{out}/{who[0]}_{n}.png'; bpy.ops.render.render(write_still=True)
