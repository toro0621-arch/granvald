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
# 横から手前へ薙ぐ一太刀：足は踏ん張ったまま、腰→胸→腕の順に体ごと回す。腕は胴の前で伸ばしたまま
LG=dict(kn=.10,wind=T(0,1.4,.4),fR=T(.95,2.5,0,4,0),fL=T(-1.35,-2.5,.14,34,26))
def Q(hz,h,t,hd,hand,blade,up,**k): return dict(LG,hip=T(0,.2+.35*(h[2]>-10),hz),hr=T(*h),tr=T(*t),hd=T(*hd),hR=T(*hand),eR=T(1,-.5,.1),wR=T(*blade),uR=T(*up),hL=T(2.35,-1.25,.75),eL=T(1,-.6,.2),sn=T(-.42,-1,.10),**k)
sw=[Q(4.75,(6,0,-26),(-2,6,-50),(-4,0,62),(2.3,-.8,3.5),(.25,-1,.42),(1,.2,-.1)),
    Q(4.60,(8,0,-18),(2,4,-38),(-6,0,46),(2.8,.6,3.5),(.75,-.60,.50),(.3,1,-.1)),
    Q(4.40,(10,0,-2),(6,0,-12),(-10,0,14),(2.75,2.0,2.9),(.92,.12,.60),(-.3,1,-.3)),
    Q(4.25,(12,0,12),(8,-3,14),(-12,0,-14),(2.05,2.9,2.1),(.42,.50,.92),(-1,.6,-.3)),
    Q(4.12,(13,0,22),(8,-6,32),(-12,0,-34),(1.50,3.15,1.2),(-.32,.72,.62),(-1,-.1,-.7)),
    Q(4.05,(13,0,28),(7,-8,46),(-10,0,-46),(1.20,3.00,.45),(-.84,.52,.16),(-.35,-.6,-.9)),
    Q(4.02,(13,0,31),(6,-9,52),(-9,0,-52),(1.15,2.85,.02),(-.90,.32,-.40),(.1,-.75,-.8))]
SH=dict(hL=T(2.3,-.3,1.0),eL=T(1,-.6,0),sn=T(-1,.1,.25))
def swing(t,**k): i=min(5,int(t)); return dict(mix(dict(IC,**sw[i]),dict(IC,**sw[i+1]),t-i),**k)
CH=dict(hL=T(2.35,1.35,.95),eL=T(1,-.4,-.4),sn=T(-.75,1,.22))
dash=dict(IC,**CH,hip=T(0,.6,4.7),hr=T(20,0,4),tr=T(12,0,-20),hd=T(-28,0,20),fR=T(.8,2.2,.55,6,-16),fL=T(-.9,-2.3,.6,8,52),hR=T(2.9,-.3,1.3),eR=T(.5,-1,.3),wR=T(.95,-.45,.38),uR=T(.3,.2,1),wind=T(0,2.,.4),ph=2.)
leap=dict(IC,**SH); leap.update(hip=T(0,.3,6.6),hr=T(4,0,-8),fR=T(1.1,.7,2.3,10,18),fL=T(-1.2,-1.3,1.5,12,48),wind=T(0,.3,-.9),ph=1.,eR=T(.6,-1,.2)); leap['hR']=T(2.1,.5,4.3); leap['wR']=T(.60,-.12,1); leap['tr']=T(2,0,-26); leap['hd']=T(6,0,22); leap['uR']=T(-1,0,.4)
AR=dict(hR=T(1.02,3.0,1.75),eR=T(1,-.6,-.2),wR=T(-.04,1,.0),uR=T(0,0,1),hL=T(2.55,.15,-.35),eL=T(1,-.6,0),sn=T(-.80,.62,.02),wp='rifle')
aim=dict(IC,**AR,hip=T(0,-.1,5.15),hr=T(3,0,-6),tr=T(5,0,-6),hd=T(-4,0,8),fR=T(1.5,-1.3,0,40,0),fL=T(-1.35,1.3,0,6,0)); rec=dict(aim,hip=T(0,-.45,5.05),hr=T(-4,0,-8),tr=T(1,0,-12),hR=T(1.10,2.60,1.95),wR=T(0,1,.10),wind=T(0,-.6,.3))
FIG={}
def add(n,p,yaw,cam=SIDE,sc=1.,at=(0,0,0)): FIG[n]=dict(p=p,yaw=yaw,cam=cam,sc=sc,at=at)
if who=='cal':
    GC=dict(d=15,z=3.6,h=15.4,t=6.0,x=-2.5)
    low=dict(IC,wp='rifle',hR=T(2.0,1.55,.35),eR=T(.8,-1,0),wR=T(-.30,1,-.42),uR=T(0,.4,1)); add('talkg',low,-22)
    add('aim',aim,-36,GC); add('rec',rec,-36,GC)
    fr=dict(aim,hr=T(4,0,8),tr=T(6,0,16),hd=T(-8,0,-20),hR=T(1.25,3.55,2.15),wR=T(-.02,1,.02),hL=T(2.5,.1,-.2),sn=T(-.95,.3,.02))
    add('front',fr,-30,dict(muz=(2.7,-.62,-.50),lens=22,look=(.05,.42,-.05)),1.22)
    add('dash',dash,-30,dict(d=11.5,z=3.2,h=15,t=5.4,x=-.5),1.35); 0 and add('leap',leap,-24,dict(d=16,z=6.5,h=17,t=8.0,x=-.4),1.35)

    W0=dict(IC,**LG); W0.update(hip=T(0,.2,4.7),hr=T(6,0,-8),tr=T(10,8,-20),hd=T(-10,-4,16),wp='sword',hL=T(2.2,-1.35,.1),eL=T(1,-.6,.2),sn=T(-.5,-1,.1))
    WC=dict(d=6.6,z=4.4,h=8.6,t=7.75,x=-.15,roll=13)
    WA=dict(W0,tr=T(10,0,8),hr=T(6,0,4),hd=T(-10,0,-18),hR=T(2.05,2.45,2.35),eR=T(1,-.3,-.3),wR=T(-.25,.35,.95),uR=T(0,1,-.2),ph=1.)
    WB=dict(W0,tr=T(14,4,-12),hr=T(6,0,-8),hd=T(-14,-2,-4),hR=T(1.15,1.75,3.55),eR=T(1,.55,-.25),wR=T(-.80,-.62,.42),uR=T(.3,.6,.8),ph=2.2)
    WC=dict(WC,z=4.6,d=6.2,t=7.65,x=.1,roll=-10)
    for i,t in enumerate((0,.35,.70,1.)): add(f'w{i}',mix(WA,WB,t),-14,WC,1.35)
    WP=dict(WB); WP.update(tr=T(16,5,-17),hd=T(-16,-2,1),hR=T(1.10,1.60,3.65),wR=T(-.80,-.70,.36),ph=3.4); add('w4',WP,-14,WC,1.35)
    FC=dict(d=10.5,z=2.0,h=14.5,t=5.2,x=-.4,roll=-9)
    for i,t in enumerate((1.5,1.9,2.3,2.7,3.1,3.5,3.9,4.6,5.3,6)): add(f'f{i}',swing(t),-74,FC,1.38)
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
    c=f['cam']
    if 'muz' in c:      # 銃口のすぐ前に置くカメラ：muz=(銃口からの前,右,上)
        cam.data.shift_y=0; m.pose(f['p'],yaw=f['yaw']); C.view_layer.update(); W_=m.b['rifle'].matrix_world; a=W_@V(m.tip['rifle']); b=W_@V(m.base['rifle']); d=(a-b).normalized(); r=d.cross(V((0,0,1))).normalized(); u=r.cross(d); q=c['muz']; cam.location=a+d*q[0]+r*q[1]+u*q[2]; hd_=m.out['head'].translation; tg=a.lerp(M.Rotation(math.radians(f['yaw']),3,'Z')@hd_*m.sc,c['look'][1])+r*c['look'][0]+u*c['look'][2]; cam.data.lens=c['lens']; cam.data.clip_start=.05; cam.rotation_euler=(tg-V(cam.location)).to_track_quat('-Z','Y').to_euler(); C.view_layer.update(); return
    cam.data.lens=36*c['d']/c['h']; x=c.get('x',0); cam.location=(x,-c['d'],c['z']); cam.data.shift_y=c.get('shift',0)/c['h']; cam.rotation_euler=(V((x,0,c.get('t',c['z'])))-V(cam.location)).to_track_quat('-Z','Y').to_euler(); C.view_layer.update()
    if c.get('roll'): cam.rotation_euler=(cam.rotation_euler.to_matrix()@M.Rotation(math.radians(c['roll']),3,'Z')).to_euler(); C.view_layer.update()
def put(p,yaw,sc):
    o=m.pose(p,yaw=yaw)
    if who=='cal': plume(m,M.Rotation(math.radians(yaw),3,'Z')@V(p['wind']),p['ph']); S_=M.Diagonal((1+(sc-1)*.7,1+(sc-1)*.7,sc,1)); e=m.b['sword']; e.matrix_world=e.matrix_world@S_; m.b['rifle'].matrix_world=m.b['rifle'].matrix_world@M.Diagonal((sc,sc,sc,1))
    C.view_layer.update(); w=p['wp']; h=(m.b[w].matrix_world if w in m.b else o['hnR']); pr=lambda v:[round((q:=w2c(C.scene,cam,v)).x,4),round(1-q.y,4)]
    return dict(head=pr(o['head']@V((0,-.75,.58))),tip=pr(h@V(m.tip[w])),base=pr(h@V(m.base[w])),chest=pr(o['tor']@V((0,-.9,1.5))),noz=[pr(o['tor']@V(n)) for n in m.noz])
MT={}
for n,f in FIG.items(): setup(f); MT[n]=put(f['p'],f['yaw'],f['sc'])
if who=='cal':     # 剣の通り道（本当の刃の位置）を細かく記録する
    for k,y,c in(('trail',-74,FIG['f0']),): setup(c); MT[k]=[put(swing(i/8),y,1.38) for i in range(49)]
json.dump(MT,open(f'{out}/{who}.json','w'))
for n,f in list(FIG.items())[::(-1 if os.environ.get('REV') else 1)]:
    if os.path.exists(f'{out}/{who[0]}_{n}.png') and not ONLY: continue
    if ONLY and n not in ONLY: continue
    setup(f); put(f['p'],f['yaw'],f['sc']); C.scene.render.filepath=f'/home/claude/proto/{out}/{who[0]}_{n}.png'; bpy.ops.render.render(write_still=True)
