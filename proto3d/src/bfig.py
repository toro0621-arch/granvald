"""戦闘アニメ用の絵：カットごとにカメラを変えて描く。python mz2fig.py cal|zekt 幅 サンプル 出力 [名前,...]"""
import sys,json,os; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_up,zekt_up,cal_mg,body
from bpy_extras.object_utils import world_to_camera_view as w2c
who,Wd,smp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; ONLY=sys.argv[5].split(',') if len(sys.argv)>5 else None; os.makedirs(out,exist_ok=True); MG=os.environ.get('MG')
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
# よろけ：足は地面に着けたまま体だけ飛ばされ、1歩、2歩と下がって踏みとどまる。[秒, 体の位置, 右足y,z, 左足y,z, 腰の高さ, 腰の傾き, 胸の傾き, 頭, ひねり, 腕の開き]
KEY=[(0,0,-.55,0,.85,0,5.42,1,1,3,0,0),(.07,-.55,-.55,0,.85,0,5.30,-10,-20,-24,16,.8),(.17,-1.6,-.55,0,.40,.75,5.35,-15,-23,-20,24,1.),(.29,-2.7,-.55,.10,-2.3,.55,5.05,-11,-15,-6,12,.9),(.38,-3.3,-.70,.35,-3.6,0,4.75,-5,-6,4,0,.7),
     (.52,-4.2,-3.4,.85,-3.6,0,4.95,-3,-8,2,-12,.7),(.66,-4.9,-6.0,.0,-3.6,0,4.45,5,8,14,-14,.5),(.80,-5.15,-6.2,0,-3.6,0,4.12,13,17,18,-8,.3),(1.0,-5.1,-6.2,0,-3.6,0,4.25,13,15,8,-2,.12),(1.3,-4.95,-6.2,0,-3.6,0,4.65,8,9,-8,0,.0)]
def stag(t,I):
    n=len(KEY); i=max(0,min(n-2,sum(k[0]<=t for k in KEY)-1)); a,b=KEY[i],KEY[i+1]; q=max(0,min(1,(t-a[0])/(b[0]-a[0]))); v=[]
    for c in range(1,12):
        sl=lambda j:0 if j in(0,n-1) else (KEY[j+1][c]-KEY[j-1][c])/(KEY[j+1][0]-KEY[j-1][0])*.8
        h=b[0]-a[0]; v.append(a[c]*(2*q**3-3*q*q+1)+h*sl(i)*(q**3-2*q*q+q)+b[c]*(3*q*q-2*q**3)+h*sl(i+1)*(q**3-q*q))
    r,ry,rz,ly,lz,hz,hp,tp,hdp,tw,ar=v; ar=max(0,ar)
    return dict(I,kn=.12,hip=T(0,0,hz),hr=T(hp,0,tw*.35),tr=T(tp,tw*.25,tw),hd=T(hdp,0,-tw*.6),fR=T(1.45,ry-r,max(0,rz),24,14*rz-6*(rz>.3)),fL=T(-1.6,ly-r,max(0,lz),14,-16*(lz>.3)+10*lz),
      hR=T(2.45+.55*ar,.75-.5*ar,.1+2.1*ar),eR=T(.7,-1,-.1),wR=T(.35+.5*ar,.75-.3*ar,-.55+.9*ar),uR=T(.2,.3,.9),hL=T(2.4+.6*ar,.75-.7*ar,.2+1.3*ar),eL=T(1,-.8,0),sn=T(-1,.35-.5*ar,.05+.2*ar),wind=T(0,0,0)),r
YT=[0,.07,.17,.27,.38,.48,.58,.68,.80,.95,1.12,1.3]
FIG={}; PRE=dict(graywolf='w',cannon='k').get(who,who[0])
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
    ICG=dict(IC,wp='rifle')
    for i,t in enumerate(YT): add(f'gy{i:02d}',dict(stag(t,ICG)[0]),-52)
    add('gev',dict(ICG,hip=T(0,-.6,4.9),hr=T(-10,10,10),tr=T(-8,8,14),hd=T(4,0,-18),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10),hR=T(2.0,1.55,.35),eR=T(.8,-1,0),wR=T(-.15,1,-.42),uR=T(0,.4,1)),-46)
    IS=dict(IC,wR=T(1,.10,-.58)); add('talk',IC,-34); ev=dict(IC,hip=T(0,-.6,4.9),hr=T(-10,10,10),tr=T(-8,8,14),hd=T(4,0,-18),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10)); add('ev',ev,-46)
    for i,t in enumerate(YT): add(f'y{i:02d}',stag(t,IC)[0],-52)
    ed=dict(IC,hR=T(2.9,1.1,.2),wR=T(.75,.45,-.55),uR=T(.4,.3,.9),tr=T(2,2,-14),hd=T(-4,0,10),hL=T(2.45,.9,.0)); add('end',ed,-20,dict(d=9,z=2.2,h=11.5,t=6.6,x=-.2,roll=-5),1.15)
    FC=dict(d=10.5,z=2.0,h=14.5,t=5.2,x=-.4,roll=-9)
    for i,t in enumerate((1.5,1.9,2.3,2.7,3.1,3.5,3.9,4.6,5.3,6)): add(f'f{i}',swing(t),-74,FC,1.38)
    # 二段斬りの2回目：左腰から右上へ斬り上げる
    b9=swing(6); RS=dict(b9,eR=T(1,-.3,.0))
    def Z(hz,h,t,hd,hand,sh,ed,hl,sn): return dict(RS,hip=T(0,.35,hz),hr=T(*h),tr=T(*t),hd=T(*hd),hR=T(*hand),wR=T(*sh),uR=T(*ed),hL=T(*hl),eL=T(1,-.6,.2),sn=T(*sn))
    rs=[Z(4.05,(14,0,20),(24,0,30),(-24,0,-40),(-.35,1.9,-.1),(-.90,-.25,-.42),(-.2,1,-.2),(2.3,-1.0,.6),(-.5,-1,.1)),
        Z(4.10,(13,0,20),(20,0,30),(-22,0,-40),(.35,2.7,.1),(-.60,.55,-.62),(.4,1,.2),(2.35,-1.0,.7),(-.5,-1,.1)),
        Z(4.20,(11,0,18),(12,0,28),(-14,0,-36),(1.25,3.1,1.0),(.10,1,-.12),(.3,.1,1),(2.4,-1.1,.8),(-.5,-1,.1)),
        Z(4.40,(6,0,16),(4,0,26),(-6,0,-32),(1.65,2.9,2.4),(.22,.78,.62),(.2,-.6,.8),(2.4,-1.2,.8),(-.5,-1,.1)),
        Z(4.60,(1,0,14),(-4,0,22),(0,0,-28),(1.80,2.3,3.6),(.02,.36,1),(.1,-1,.3),(2.35,-1.2,.7),(-.5,-1,.1)),
        Z(4.68,(-1,0,12),(-8,0,18),(2,0,-24),(1.85,1.8,4.0),(-.30,-.02,1),(0,-1,0),(2.3,-1.2,.6),(-.5,-1,.1))]
    rise=lambda t:(lambda i:mix(rs[i],rs[i+1],t-i))(min(4,int(t)))
    for i,t in enumerate((0,.6,1.1,1.6,2.1,2.7,3.4,4.2,5)): add(f'g{i}',rise(t),-74,FC,1.38)
    zn=dict(b9,hip=T(0,.2,3.95),hr=T(14,0,4),tr=T(12,0,-10),hd=T(-20,0,8),fL=T(-1.75,1.9,0,12,0),fR=T(1.75,-2.1,.14,40,26),hR=T(2.85,.7,.75),eR=T(.6,-1,.1),wR=T(.92,.34,.02),uR=T(.1,.1,-1),hL=T(2.3,-.9,.5),eL=T(1,-.6,.2),sn=T(-.6,-1,.1))
    add('zan',zn,-26,dict(d=11,z=2.2,h=16.5,t=5.6,x=-.9,roll=4),1.38)
elif who=='hound':
    from hound_anim import IDLE_H
    I=dict(IDLE_H,kn=.12); HG=dict(d=15,z=3.2,h=14.0,t=5.2,x=1.6); HS=dict(d=26,z=2.6,h=14.0,shift=3.5); HD=dict(d=10.5,z=2.0,h=15.4,t=5.1,x=2.7,roll=6)
    add('idle',I,46,HS)
    tk=dict(I,hL=T(2.35,1.9,.75),eL=T(1,-.8,-.2),tr=T(12,0,-12),hr=T(5,0,-4)); add('talkg',tk,32,HS)
    aim=dict(I,hip=T(0,-.1,4.55),hr=T(7,0,-8),tr=T(8,0,-16),fR=T(1.45,-1.6,0,42,0),fL=T(-1.45,1.6,0,6,0),hL=T(1.45,3.4,1.75),eL=T(1,-.5,-.5),hR=T(3.0,-.5,.5),eR=T(1,-.8,.2)); rec=dict(aim,hip=T(0,-.38,4.55),tr=T(2,0,-20),hL=T(1.55,2.95,2.05))
    add('aim',aim,76,HG); add('rec',rec,76,HG)
    add('front',dict(aim,hr=T(6,0,-4),tr=T(8,0,-8),hL=T(1.75,3.4,1.75)),24,dict(muz=(1.35,.50,-.42),lens=19,look=(-.02,.40,.05)))
    dash=dict(I,hip=T(0,.6,4.45),hr=T(20,0,-6),tr=T(14,0,-10),fR=T(1.1,-2.0,.5,14,46),fL=T(-1.15,2.0,.5,8,-14),hR=T(2.35,2.3,2.0),eR=T(.6,-.6,-1),hL=T(2.9,-.3,.9),eL=T(1,-.8,.2))
    for k in range(3): add(f'dash{k}',dict(dash,spin=k*2.094),36,dict(d=11.5,z=3.0,h=13.8,t=4.9,x=.6))
    df=dict(I,hip=T(0,.2,4.6),hr=T(8,0,6),tr=T(10,0,14),fR=T(1.3,1.4,0,8,0),fL=T(-1.3,-1.5,.1,30,20),hR=T(1.95,3.0,2.05),eR=T(1,-.6,-.2),hL=T(2.9,-.2,.6))
    for k in range(4): add(f'w{k}',dict(df,spin=k*1.571),-22,dict(muz=(1.0,-.62,-.42),lens=18,look=(.05,.36,.10),drill=1))
    F_=dict(fR=T(1.2,2.0,0,6,0),fL=T(-1.35,-2.3,.12,34,26),kn=.12)
    pull=dict(I,**{**F_,'hip':T(0,-.2,4.6),'hr':T(4,0,-14),'tr':T(4,0,-30),'hR':T(2.6,.3,1.6),'eR':T(.4,-1,-.1),'hL':T(2.3,1.6,1.0)}); mid=dict(pull,hip=T(0,.6,4.3),hr=T(9,0,2),tr=T(8,0,-2),hR=T(1.95,2.6,2.45),eR=T(.6,-.5,-1),hL=T(2.7,.6,.7)); end=dict(pull,hip=T(0,1.1,4.05),hr=T(12,0,10),tr=T(9,0,20),hR=T(1.45,3.6,2.75),eR=T(.6,-.2,-1),hL=T(2.9,-.5,.6))
    for n,p_,sp in(('f0',pull,0),('f1',mix(pull,mid,.55),1.6),('f2',mid,3.0),('f3',mix(mid,end,.6),4.4)): add(n,dict(p_,spin=sp),58,HD)
    for k in range(4): j=.06*(-1)**k; add(f'gr{k}',dict(end,spin=5+k*1.571,tr=T(9+j*20,j*14,20),hip=T(j,1.1,4.05+j*.4),hR=T(1.45+j,3.6,2.75-j)),58,HD)
    ev=dict(I,hip=T(0,-.6,4.5),hr=T(-8,8,10),tr=T(-4,8,14),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10),hR=T(3.0,.2,.9),hL=T(2.9,.5,.8)); add('ev',ev,46,HS)
    for i,t in enumerate(YT):
        q=stag(t,I)[0]; q.update(hip=T(0,0,q['hip'][2]*.93),tr=T(q['tr'][0]*.7+8*(t>.8),q['tr'][1],q['tr'][2]),hR=T(q['hR'][0]+.45,q['hR'][1],q['hR'][2]),hL=T(q['hL'][0]+.35,q['hL'][1],q['hL'][2])); add(f'y{i:02d}',q,50,HS)
elif who=='golm':
    from mech import IDLE_G
    I=dict(IDLE_G,kn=.14); GS=dict(d=26,z=2.6,h=15.5,shift=4.0); GG=dict(d=15,z=3.0,h=16.8,t=6.1,x=1.0); GF=dict(d=11.5,z=2.0,h=19.5,t=6.6,x=2.7,roll=5)
    add('idle',I,46,GS); add('talkg',dict(I,hL=T(2.9,1.6,.5),tr=T(8,0,-12)),32,GS)
    AI=dict(I,hip=T(0,-.1,4.55),hr=T(5,0,-4),tr=T(6,0,-6),hd=T(-8,0,8),fR=T(1.7,-1.6,0,42,0),fL=T(-1.7,1.6,0,8,0),hR=T(3.0,.2,-.2),hL=T(2.7,1.3,.5))
    for i,(c,t_) in enumerate(((-8,0),(30,.4),(66,.8))): add(f'k{i}',dict(AI,cn=c,hip=T(0,-.1,4.95-.4*t_)),64+12*t_,GG)
    add('aim',dict(AI,cn=80),78,GG); add('rec',dict(AI,cn=72,hip=T(0,-.5,4.4),hr=T(-2,0,-6),tr=T(-2,0,-10)),78,GG)
    add('front',dict(AI,cn=78),18,dict(muz=(2.3,.10,-.50),lens=20,look=(-.02,.42,-.12)))
    S0=dict(I,hip=T(.25,.3,4.75),hr=T(10,4,-8),tr=T(12,-4,-16),hd=T(-16,0,14),hR=T(2.7,-.2,1.9),eR=T(1,-.7,-.3),wR=T(.15,-.72,.75),uR=T(0,1,.4),hL=T(2.8,1.5,.6))
    # 重い突進：左右の足で交互に踏み込む。ハンマーは肩にかつぐ
    import gait3; GK=type('G',(),dict(kl=1.,sc=1.)); gait3.CF['golm']=dict(w=1.15,toe=12,hz=4.95,sink=.80,slow=.50,lift=1.25,lean=13,nod=9,sway=.50,arm=.95,roll=7)
    S1=dict(I,hR=T(2.45,.35,2.0),eR=T(1,-.7,-.4),wR=T(.10,-.78,.72),uR=T(0,1,.4),hL=T(2.75,.9,.35),eL=T(1,-.6,.1)); wk,wd=gait3.make('golm',S1,GK); NW=20
    for i in range(NW):
        t_=2*i/NW; q=wk(t_); d=.5+.5*math.cos(2*math.pi*(t_%1-.24)); q.update(hR=T(2.45,.35+.12*d,2.05-.30*d),wR=T(.10,-.78,.72-.22*d),eR=S1['eR'],kn=.10,hd=T(q['hd'][0],0,q['hd'][2]+10)); add(f's{i:02d}',q,52,dict(d=13,z=2.4,h=16.5,t=6.0,x=.3))
    json.dump(dict(A=3.1/((1+(GK.kl-1)*.8)*GK.sc),d=[round(wd(2*i/40),4) for i in range(41)]),open(f'{out}/walkg.json','w')) if os.path.isdir(out) else None
    LG=dict(fR=T(1.6,1.9,0,8,0),fL=T(-1.6,-1.7,.10,30,20),kn=.14,two=-.35)
    def X(hz,h,t,hd,hand,sh,ed): return dict(I,**{**LG,'hip':T(0,.3,hz),'hr':T(*h),'tr':T(*t),'hd':T(*hd),'hR':T(*hand),'eR':T(1,-.4,.1),'wR':T(*sh),'uR':T(*ed),'eL':T(1,-.4,.1)})
    ch=[X(5.0,(-4,0,-6),(-10,2,-18),(6,0,22),(.95,.4,4.7),(.22,-.42,1),(0,.6,1)),X(5.0,(0,0,-2),(-4,0,-6),(-2,0,8),(.55,1.5,4.7),(.03,-.35,1),(0,1,.3)),X(4.7,(8,0,2),(8,0,0),(-10,0,0),(.55,3.0,3.6),(0,.45,.95),(0,1,-.4)),
        X(4.3,(14,0,4),(18,0,6),(-20,0,-8),(.50,3.4,2.0),(0,.95,.30),(0,.3,-1)),X(4.05,(18,0,6),(26,0,10),(-28,0,-14),(.45,3.2,.7),(0,1,-.12),(0,-.1,-1)),X(3.95,(20,0,6),(30,0,10),(-32,0,-14),(.45,3.0,.2),(0,.97,-.25),(0,-.2,-1))]
    chop=lambda t:(lambda i:mix(ch[i],ch[i+1],t-i))(min(4,int(t)))
    for i,t in enumerate((0,.8,1.5,2.2,3.0,4.0,5.0)): add(f'f{i}',chop(t),56,GF)
    w0=X(4.6,(6,0,2),(14,0,4),(-14,0,-4),(.7,2.4,.9),(.35,.45,-.8),(0,1,.4)); w1=X(5.1,(-4,0,-8),(-6,2,-14),(-6,0,16),(1.25,.3,4.6),(.30,-.16,1),(0,.4,1))
    for i,t in enumerate((0,.24,.42,.50)): add(f'w{i}',mix(w0,w1,t),14,dict(d=9.5,z=2.0,h=17.5,t=9.0,x=-.2,roll=7))
    ev=dict(I,hip=T(0,-.6,4.6),hr=T(-8,8,8),tr=T(-4,6,12),hd=T(4,0,-14),fR=T(1.8,-1.8,.5,24,28),fL=T(-1.5,.9,.15,14,-10)); add('ev',ev,46,GS)
    for i,t in enumerate(YT):
        q=stag(t,I)[0]; q.update(hip=T(0,0,q['hip'][2]*.93),tr=T(q['tr'][0]*.75+6,q['tr'][1],q['tr'][2]),hR=T(q['hR'][0]+.5,q['hR'][1],q['hR'][2]-.3),hL=T(q['hL'][0]+.5,q['hL'][1],q['hL'][2]-.2),wR=T(.35,.6+.2*q['wR'][2],min(.6,q['wR'][2]*.9-.3))); add(f'y{i:02d}',q,50,GS)
    add('win',dict(S0,hip=T(0,0,5.0),hr=T(0,0,-6),tr=T(4,0,-10),hd=T(-4,0,10),fR=T(1.7,-.6,0,24,0),fL=T(-1.6,.8,0,14,0),hL=T(2.9,.5,-.1)),10,dict(d=9,z=3.4,h=11.5,t=7.6,x=0,roll=-3))
elif who=='truck':
    TS=dict(d=26,z=2.7,h=16.0,shift=4.13,x=-.35); TG=dict(d=15,z=3.2,h=14.0,t=5.2,x=-1.9); N=dict(wp='none')
    add('talkg',N,-50,TS); add('aim',dict(N,pitch=0),-72,TG); add('rec',dict(N,pitch=-1.6,bob=-.05,oy=.22),-72,TG)
    add('front',N,-22,dict(muz=(1.5,-.62,.22),lens=20,look=(.10,.30,-.30)))
    add('ev',dict(N,pitch=5,bob=.05,roll=1.2,rz=3),-44,TS)
    for i,(pi,bo,rz) in enumerate(((-8,.38,-4),(-4.5,.20,3),(5,.0,2),(1.5,-.05,0))): add(f'y{i}',dict(N,pitch=pi,bob=bo,roll=i*.8,rz=rz),-54,TS)
elif who=='graywolf':
    import stands,gait4,gait3; m,I=None,None; reset(); m0,I=stands.make('graywolf'); GKL=m0.kl; GSC=m0.sc; reset(); MATS.clear()
    GS=dict(d=26,z=2.6,h=16.4,shift=4.2); GG=dict(d=15,z=3.0,h=17.2,t=5.9,x=1.6); GF=dict(d=11.5,z=2.0,h=19.5,t=6.4,x=2.5,roll=5)
    add('idle',I,46,GS); A_=dict(eR=T(.7,-1,.35),wR=T(-.02,1,.02),uR=T(0,0,1))
    add('talkg',dict(I,hR=T(3.1,1.7,.9),**dict(A_,wR=T(.05,1,-.35)),tr=T(12,0,-8),spin=.3),34,GS)
    aim=dict(I,**A_); aim.update(hip=T(0,-.1,4.25),hr=T(6,0,8),tr=T(9,0,14),hd=T(-13,0,-18),fR=T(2.1,1.3,0,16,0),fL=T(-2.1,-1.5,0,44,0),hR=T(2.95,1.75,1.95),eR=T(.35,-1,-.75)); rec=dict(aim,hip=T(0,-.30,4.2),tr=T(5,0,16),hR=T(2.98,1.45,2.0))
    for k in range(3): add(f'aim{k}',dict(aim,spin=k*.349),50,GG); add(f'rec{k}',dict(rec,spin=k*.349+.17),50,GG); add(f'front{k}',dict(aim,tr=T(9,0,8),hd=T(-13,0,-10),spin=k*.349),24,dict(muz=(1.9,.75,-.62),lens=19,look=(-.05,.42,.05)))
    GK=type('G',(),dict(kl=GKL,sc=GSC)); wk,wd=gait4.make('graywolf',I,GK,True); NW=20
    for i in range(NW): add(f's{i:02d}',dict(wk(2*i/NW),wL=T(.42,-.42,.95),uL=T(-.2,1,.4)),52,dict(d=13,z=2.4,h=17.2,t=6.0,x=.3))
    json.dump(dict(A=3.1/((1+(GKL-1)*.8)*GSC),d=[round(wd(2*i/40),4) for i in range(41)]),open(f'{out}/walkw.json','w'))
    LG=dict(fL=T(-1.75,2.1,0,8,0),fR=T(2.0,-1.9,.12,34,24),kn=.2)
    def X(hz,h,t,hd,hand,sh,ed,gr=(3.7,-.6,.3)): return dict(I,**{**LG,'hip':T(0,.35,hz),'hr':T(*h),'tr':T(*t),'hd':T(*hd),'hL':T(*hand),'eL':T(1,-.5,.1),'wL':T(*sh),'uL':T(*ed),'hR':T(*gr),'wR':T(.15,-.25,-1)})
    ch=[X(4.65,(-2,0,10),(-6,0,26),(2,0,-32),(3.1,1.2,5.0),(.05,.28,1),(0,1,-.2)),X(4.60,(2,0,6),(0,0,14),(-4,0,-18),(2.6,1.3,4.9),(.05,.0,1),(0,1,.1)),X(4.35,(8,0,0),(10,0,0),(-14,0,0),(2.0,2.8,3.9),(-.10,.45,.95),(0,1,-.4)),
        X(4.05,(13,0,-8),(18,0,-16),(-22,0,20),(1.3,3.5,2.3),(-.25,1,.25),(-.2,.3,-1)),X(3.85,(16,0,-14),(24,0,-28),(-26,0,34),(.5,3.4,.9),(-.45,.95,-.25),(-.5,-.2,-1)),X(3.75,(17,0,-17),(28,0,-34),(-28,0,42),(-.1,3.1,.1),(-.70,.70,-.40),(-.7,-.6,-.8))]
    chop=lambda t:(lambda i:mix(ch[i],ch[i+1],t-i))(min(4,int(t)))
    for i,t in enumerate((0,.8,1.6,2.4,3.2,4.1,5.0)): add(f'f{i}',chop(t),58,GF)
    rs=[ch[5],X(3.85,(15,0,-12),(22,0,-24),(-24,0,30),(.7,3.5,.5),(-.35,1,-.35),(.2,.4,1)),X(4.10,(9,0,-2),(12,0,-6),(-14,0,8),(1.8,3.4,1.9),(.10,1,.25),(.4,-.1,1)),X(4.45,(1,0,8),(0,0,14),(-4,0,-14),(2.7,2.3,3.7),(.30,.55,.85),(.3,-.8,.6)),X(4.75,(-4,0,14),(-9,0,26),(2,0,-26),(3.2,1.0,4.8),(.35,-.05,1),(.2,-1,0)),X(4.75,(-5,0,16),(-12,0,30),(4,0,-30),(3.4,.4,4.9),(.45,-.40,.9),(.2,-1,-.4))]
    rise=lambda t:(lambda i:mix(rs[i],rs[i+1],t-i))(min(4,int(t)))
    for i,t in enumerate((.3,1.0,1.7,2.4,3.1,4.0,5.0)): add(f'g{i}',rise(t),58,GF)
    w0=X(4.3,(6,0,-4),(12,0,-8),(-16,0,8),(3.3,1.6,1.9),(.55,.35,.8),(-.8,.7,.2)); w1=X(4.6,(0,0,4),(0,0,6),(-8,0,-8),(3.5,.6,4.5),(.42,.62,1),(-1,0,.42))
    for i,t in enumerate((0,.4,.75,1.)): add(f'w{i}',mix(w0,w1,t),18,dict(d=9.5,z=2.0,h=19.0,t=8.6,x=1.3,roll=7))
    add('low',dict(I,kn=.45,hip=T(0,.3,3.0),hr=T(24,0,0),tr=T(26,0,-6),hd=T(-46,0,6),fR=T(2.3,-1.5,.1,40,20),fL=T(-2.2,1.2,0,30,0),hR=T(3.2,2.7,.3),eR=T(1,-.3,.7),wR=T(0,.45,-1),hL=T(3.6,-.7,1.9),eL=T(1,-.3,.6),wL=T(.05,-.05,1),uL=T(-1,.4,0)),30,dict(d=10,z=1.7,h=13.0,t=4.6,x=.4,roll=-5))
    add('leap',dict(I,kn=.4,hip=T(0,0,6.0),hr=T(26,0,6),tr=T(8,0,6),hd=T(-34,0,-10),fR=T(1.7,-2.0,1.8,20,60),fL=T(-1.8,1.4,2.3,20,10),hR=T(3.7,.9,1.6),eR=T(1,-.6,.3),wR=T(.35,.8,-.6),hL=T(3.0,.6,4.9),eL=T(1,-.4,.2),wL=T(.55,.62,.9),uL=T(-.8,0,.7)),24,dict(d=9.5,z=1.2,h=18.5,t=8.0,x=.3,roll=8))
    add('zan',X(3.9,(14,0,-6),(16,0,12),(-24,0,-14),(3.5,1.2,.6),(.9,.35,-.1),(.1,.1,-1),(3.6,.9,.2)),26,dict(d=11,z=2.2,h=20,t=6.4,x=2.4,roll=-4))
    add('ev',dict(I,hip=T(0,-.6,4.2),hr=T(-8,8,8),tr=T(-2,6,10),hd=T(0,0,-12),fR=T(2.1,-1.8,.5,24,28),fL=T(-1.9,.9,.15,14,-10)),46,GS)
    for i,t in enumerate(YT):
        q=stag(t,I)[0]; a=max(0,min(1,t/.07))*max(0,min(1,(1.3-t)/.5)); a=a*a*(3-2*a); z=q['hip'][2]*.80+.05
        q.update(kn=.22,hip=T(0,0,z),tr=T(q['tr'][0]*.75+6,q['tr'][1],q['tr'][2]),fR=T(1.95,*q['fR'][1:]),fL=T(-2.0,*q['fL'][1:]),hR=T(3.7+.25*a,1.0-.9*a,-.35+1.6*a),eR=T(1,-.6,.1),wR=T(.35*a,.3+.3*a,-1+.35*a),hL=T(3.35+.45*a,1.75-1.3*a,1.55+.9*a),eL=T(1,.1-.5*a,-.9+.8*a),wL=T(.38-.05*a,-.62+.45*a,.78+.2*a),uL=T(1-.4*a,.3,-.25)); add(f'y{i:02d}',q,50,GS)
    add('win',dict(I,hip=T(0,0,4.5),hr=T(2,0,-6),tr=T(7,0,-6),hd=T(-10,0,8)),12,dict(d=9,z=3.0,h=12.5,t=6.6,x=.9,roll=-3))
elif who=='cannon':
    import stands
    if MG: stands.hold=lambda m,*a,**k:m; stands.put=lambda m,*a,**k:m
    reset(); m0,I=stands.make('cannon'); TIP=m0.b_h@V((0,0,4.96)); BAS=m0.b_h@V((0,0,2.0)); reset(); MATS.clear()
    I=dict(I,kn=.12); KS=dict(d=26,z=2.6,h=15.5,shift=4.0); GC=dict(d=15,z=3.2,h=15.4,t=5.6,x=-2.2)
    SHL=dict(hL=T(2.35,1.0,-.1),eL=T(1,-.7,-.1),sn=T(-.75,.8,.05))
    if not MG:
        add('idle',I,-46,KS); add('talkg',dict(I,tr=T(5,0,6)),-34,KS)
        S0=dict(I,**SHL,hip=T(0,-.1,5.0),hr=T(4,0,0),tr=T(4,0,2),hd=T(-6,0,-2),fR=T(1.25,-1.2,0,30,0),fL=T(-1.35,1.1,0,6,0))
        S1=dict(S0,hip=T(0,-.25,3.15),hr=T(0,0,4),tr=T(8,0,4),hd=T(-6,0,-6),fR=T(1.15,-2.3,.78,14,62),fL=T(-1.35,1.55,0,8,0),hL=T(2.1,1.9,-.5),sn=T(-.55,1,.05))
        for i,t in enumerate((.25,.65)): add(f'k{i}',mix(S0,S1,t),-60,GC)
        add('k2',dict(S1,hip=T(0,-.25,2.95),tr=T(13,0,4)),-66,GC); add('aim',S1,-68,GC); add('rec',dict(S1,hip=T(0,-.60,3.12),hr=T(-5,0,4),tr=T(-2,0,8),hd=T(2,0,-10)),-68,GC); add('rec2',dict(S1,hip=T(0,-.42,3.13),hr=T(-2,0,4),tr=T(3,0,6),hd=T(-2,0,-8)),-68,GC)
        add('front',dict(S1,tr=T(8,0,0),hd=T(-8,0,-4)),-20,dict(muz=(2.3,-.95,-.55),lens=20,look=(.05,.40,-.10)))
        for i,t in enumerate(YT): add(f'y{i:02d}',stag(t,I)[0],-52,KS)
        add('ev',dict(I,hip=T(0,-.6,4.7),hr=T(-10,10,10),tr=T(-8,8,14),hd=T(4,0,-18),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10)),-46,KS)
    else:
        low=dict(I,wp='rifle',hR=T(2.0,1.55,.35),eR=T(.8,-1,0),wR=T(-.20,1,-.42),uR=T(0,.4,1)); add('mtalk',low,-34,KS)
        aim=dict(I,**AR); aim.update(hip=T(0,-.1,5.0),hr=T(3,0,-6),tr=T(5,0,-6),hd=T(-4,0,8),fR=T(1.6,-1.3,0,40,0),fL=T(-1.5,1.3,0,6,0),hR=T(1.10,2.75,1.60)); add('maim',aim,-40,GC); add('mrec',dict(aim,hip=T(0,-.3,4.95),tr=T(2,0,-9),hR=T(1.12,2.5,1.72)),-40,GC)
        add('mfront',dict(aim,hr=T(4,0,8),tr=T(6,0,14),hd=T(-8,0,-20),hR=T(1.35,3.3,1.95),wR=T(-.02,1,.02),hL=T(2.5,.1,-.2),sn=T(-.95,.3,.02)),-30,dict(muz=(2.3,-.66,-.50),lens=21,look=(.05,.42,-.05)))
        IR_=dict(low)
        for i,t in enumerate(YT): add(f'my{i:02d}',stag(t,IR_)[0],-52,KS)
        add('mev',dict(IR_,hip=T(0,-.6,4.7),hr=T(-10,10,10),tr=T(-8,8,14),hd=T(4,0,-18),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10)),-46,KS)
else:
    ax=dict(IZ,wp='axe'); GZ=dict(d=15,z=3.6,h=15.4,t=6.0,x=2.5)
    add('idle',dict(IZ,hR=T(2.0,1.35,.55),wR=T(-.15,1,-.25),uR=T(0,.3,1)),52); low=dict(IZ,hR=T(2.0,1.55,.35),eR=T(.8,-1,0),wR=T(-.05,1,-.42),uR=T(0,.4,1)); add('talkg',low,30)
    AZ=dict(AR,hR=T(1.10,2.75,1.70)); aim=dict(IZ,**AZ); aim.update(hip=T(0,-.1,5.05),hr=T(3,0,-6),tr=T(6,0,-6),hd=T(-6,0,10),fR=T(1.6,-1.2,0,40,0),fL=T(-1.55,1.3,0,6,0)); rec=dict(aim); rec.update(hip=T(0,-.45,4.95),hr=T(-4,0,-8),tr=T(1,0,-12),hR=T(1.15,2.40,1.90),wR=T(0,1,.10))
    add('aim',aim,62,GZ); add('rec',rec,62,GZ)
    fr=dict(aim); fr.update(hr=T(4,0,-6),tr=T(6,0,-14),hd=T(-10,0,16),hR=T(1.30,3.15,2.05),wR=T(-.04,1,.02),hL=T(2.5,.1,-.2),sn=T(-.95,.3,.02)); fr.update(tr=T(6,0,16),hr=T(4,0,8),hd=T(-10,0,-20),hR=T(1.35,3.45,2.0)); add('front',fr,-30,dict(muz=(2.6,-.66,-.55),lens=22,look=(.05,.42,-.05)),1.18)
    D1=dict(ax,hip=T(0,.6,4.6),hr=T(20,0,-4),tr=T(12,0,16),hd=T(-28,0,-12),fL=T(-1.1,2.1,.5,8,-16),fR=T(1.1,-2.2,.6,10,50),hL=T(2.35,1.35,.95),eL=T(1,-.4,-.4),sn=T(-.75,1,.22),hR=T(2.7,.2,.9),eR=T(.6,-1,.2),wR=T(.55,-.55,.75),uR=T(.2,1,.4)); add('dash',D1,32,dict(d=11.5,z=3.2,h=15,t=5.4,x=.5),1.25)
    LZ=dict(kn=.12,fR=T(1.15,2.3,0,8,0),fL=T(-1.55,-2.3,.14,34,26),hL=T(2.4,-1.1,.5),eL=T(1,-.6,.2),sn=T(-.5,-1,.1))
    def X(hz,h,t,hd,hand,sh,ed): return dict(ax,**{**LZ,'hip':T(0,.35,hz),'hr':T(*h),'tr':T(*t),'hd':T(*hd),'hR':T(*hand),'eR':T(1,-.35,.1),'wR':T(*sh),'uR':T(*ed)})
    ch=[X(4.75,(-2,0,-14),(-8,6,-28),(4,0,36),(2.0,.1,4.0),(.15,-.95,.40),(0,.4,1)),X(4.70,(2,0,-8),(-2,3,-18),(-2,0,22),(1.85,1.3,4.2),(.10,-.45,1),(0,1,.4)),X(4.45,(8,0,2),(8,0,-2),(-10,0,2),(1.55,2.6,3.5),(.05,.15,1),(0,1,-.1)),
        X(4.20,(13,0,10),(17,0,12),(-20,0,-16),(1.20,3.1,2.2),(.0,.62,.80),(0,.8,-.6)),X(4.02,(16,0,16),(25,-3,22),(-28,0,-28),(.95,3.0,1.0),(-.05,.95,.45),(0,.4,-1)),X(3.92,(17,0,20),(31,-4,28),(-32,0,-36),(.80,2.7,-.2),(-.10,1,.0),(0,0,-1))]
    chop=lambda t:(lambda i:mix(ch[i],ch[i+1],t-i))(min(4,int(t)))
    WZ=dict(d=6.4,z=4.6,h=8.8,t=7.5,x=-.1,roll=10); w0=X(4.7,(6,0,6),(10,0,14),(-10,0,-10),(2.1,2.3,2.2),(.10,.40,1),(0,1,-.2)); w1=X(4.75,(4,0,-6),(10,6,-22),(-12,0,34),(1.75,.75,3.95),(-.35,-.90,.55),(0,.5,1))
    for i,t in enumerate((0,.4,.75,1.)): add(f'w{i}',dict(mix(w0,w1,t)),16,WZ,1.25)
    wp=dict(w1); wp.update(tr=T(12,7,-26),hR=T(1.75,.55,4.0)); add('w4',wp,16,WZ,1.25)
    FZ=dict(d=11.5,z=2.2,h=18.5,t=6.3,x=2.6,roll=7)
    for i,t in enumerate((.6,1.2,1.8,2.4,3.0,3.6,4.2,5.0)): add(f'f{i}',chop(t),58,FZ,1.28)
    ev=dict(IZ,hip=T(0,-.6,4.7),hr=T(-10,10,10),tr=T(-8,8,14),hd=T(4,0,-18),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10)); add('ev',ev,46)
    for i,t in enumerate(YT): add(f'y{i:02d}',stag(t,IZ)[0],52)
    IZA=dict(IZ,wp='axe',hR=T(2.6,.5,.0),wR=T(.95,.25,-.45),uR=T(0,.3,-1))
    for i,t in enumerate(YT): add(f'ay{i:02d}',(lambda q:dict(q,hR=T(q['hR'][0]+.12,q['hR'][1]-.2,q['hR'][2]),wR=T(.95,.25,q['wR'][2]+.1),uR=T(0,.3,-1)))(stag(t,IZA)[0]),52)
    add('aev',dict(IZA,hip=T(0,-.6,4.7),hr=T(-10,10,10),tr=T(-8,8,14),hd=T(4,0,-18),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10)),46); add('aidle',IZA,52)
if MG and who=='cal':
    FIG.clear(); GM=dict(d=15,z=3.4,h=14.6,t=5.6,x=-1.6)
    MA=dict(IC,wp='rifle',hR=T(.80,.95,.62),eR=T(1,-.7,-.1),wR=T(.42,1,.02),uR=T(0,0,1),eL=T(1,-.1,-.5),sn=T(-1,0,0))
    ma=dict(MA,hR=T(.62,.42,.55),wR=T(.12,1,.03),hip=T(0,.1,4.35),hr=T(5,0,4),tr=T(8,0,-2),hd=T(-10,0,-2),fR=T(1.75,-2.5,0,44,0),fL=T(-1.7,2.2,0,4,0)); add('maim',ma,-56,GM,1.12)
    mt=dict(MA,hR=T(.62,.42,.42),wR=T(.10,1,-.32),tr=T(3,0,-4),hd=T(-2,0,4)); add('mtalk',mt,-40,SIDE,1.1)
    mk_=dict(ma); mk_.update(hip=T(0,-.12,4.32),tr=T(4,0,0),hR=T(.64,.20,.60),wR=T(.12,1,.07)); add('mrec',mk_,-56,GM,1.12)
    mf=dict(ma); mf.update(hr=T(5,0,4),tr=T(8,0,8),hd=T(-10,0,-14),hR=T(.70,.45,.70),wR=T(.0,1,.02)); add('mfront',mf,-30,dict(muz=(2.3,-.75,.62),lens=21,look=(.05,.42,.30)),1.15)
    hm=dict(eR=T(1,-.7,-.1),eL=T(1,-.1,-.5),wp='rifle',uR=T(0,0,1),sn=T(-1,0,0),su=T(0,0,1) if 'su' not in IC else IC['su'])
    def stg(t): q=stag(t,IC)[0]; a=max(0,q['hR'][2]-.1)/2.1; return dict(q,**hm,hR=T(.62,.42,.40+.35*a),wR=T(.10,1,-.30+.75*a))
    for i,t in enumerate(YT): add(f'my{i:02d}',stg(t),-52,SIDE,1.1)
    add('mev',dict(mt,hip=T(0,-.6,4.9),hr=T(-10,10,10),tr=T(-8,8,8),hd=T(4,0,-12),fR=T(1.7,-1.9,.5,20,30),fL=T(-1.3,.9,.15,10,-10)),-46,SIDE,1.1)
reset(); MATS.clear(); PAD=int(os.environ.get('PAD','0'));cam=scene((Wd+2*PAD,Wd*5//4),20,0,smp); m=__import__('stands').make(who)[0] if who in('graywolf','cannon') else cal_mg.make() if MG else cal_up.make() if who=='cal' else __import__('variants').truck()[0] if who=='truck' else __import__('golm_up').make() if who=='golm' else body.make('hound') if who=='hound' else zekt_up.make(); hd.lights(); C.scene.cycles.max_bounces=5; catcher(); cam.data.type='PERSP'; cam.data.sensor_fit='VERTICAL'; cam.data.sensor_height=36.
for _k in('m_hole',):      # 砲口は光を受けない真っ黒にして、穴に見せる
    if who in('graywolf','cannon') and _k in MATS:
        q=MATS[_k].node_tree; [q.nodes.remove(x) for x in list(q.nodes) if x.type!='OUTPUT_MATERIAL']; e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(.004,.004,.006,1); q.links.new(e.outputs[0],[x for x in q.nodes if x.type=='OUTPUT_MATERIAL'][0].inputs[0])
def gtip(o,drill=0):
    if who=='graywolf': W_=m.b['drill'].matrix_world; return W_@V((0,0,-3.73)),W_@V((0,0,-1.8))
    if who=='cannon' and not MG: W_=m.out['tor']; return W_@TIP,W_@BAS
    if who=='truck': W_=m.b['body'].matrix_world; return W_@V((0,-5.6,4.34)),W_@V((0,-3.6,4.34))
    if who=='golm': return m.gun
    if who=='hound': k='faR' if drill else 'faL'; q=[V((0,0,-4.75)),V((0,0,-1.8))] if drill else [V((0,-.10,-3.25)),V((0,-.10,-1.6))]; return o[k]@q[0],o[k]@q[1]
    W_=m.b['rifle'].matrix_world; return W_@V(m.tip['rifle']),W_@V(m.base['rifle'])
def setup(f):
    c=f['cam']
    if 'muz' in c:      # 銃口のすぐ前に置くカメラ：muz=(銃口からの前,右,上)
        cam.data.shift_y=0; put(f['p'],f['yaw'],1.); C.view_layer.update(); a,b=gtip(getattr(m,'out',None),'drill' in c); d=(a-b).normalized(); r=d.cross(V((0,0,1))).normalized(); u=r.cross(d); q=c['muz']; cam.location=a+d*q[0]+r*q[1]+u*q[2]; hd_=V((0,-3.8,3.2)) if who=='truck' else m.out['head'].translation; tg=a.lerp(M.Rotation(math.radians(f['yaw']),3,'Z')@hd_*m.sc,c['look'][1])+r*c['look'][0]+u*c['look'][2]; cam.data.lens=c['lens']; cam.data.clip_start=.05; cam.rotation_euler=(tg-V(cam.location)).to_track_quat('-Z','Y').to_euler(); C.view_layer.update(); return
    cam.data.lens=36*c['d']/c['h']; x=c.get('x',0); cam.location=(x,-c['d'],c['z']); cam.data.shift_y=c.get('shift',0)/c['h']; cam.rotation_euler=(V((x,0,c.get('t',c['z'])))-V(cam.location)).to_track_quat('-Z','Y').to_euler(); C.view_layer.update()
    if c.get('roll'): cam.rotation_euler=(cam.rotation_euler.to_matrix()@M.Rotation(math.radians(c['roll']),3,'Z')).to_euler(); C.view_layer.update()
def put(p,yaw,sc):
    if who=='truck':
        import mech; mech.pose_truck(m,yaw+p.get('rz',0),p.get('roll',0),p.get('bob',0),p.get('pitch',0)); C.view_layer.update(); W_=m.b['body'].matrix_world; pr=lambda v:[round((q:=w2c(C.scene,cam,v)).x,4),round(1-q.y,4)]; return dict(head=pr(W_@V((-1.12,-4.95,1.9))),tip=pr(W_@V((0,-5.6,4.34))),base=pr(W_@V((0,-3.6,4.34))),chest=pr(W_@V((0,-.5,3.2))),noz=[])
    o=m.pose(p,yaw=yaw)
    if who=='cal': plume(m,M.Rotation(math.radians(yaw),3,'Z')@V(p['wind']),p['ph']); S_=M.Diagonal((1+(sc-1)*.7,1+(sc-1)*.7,sc,1)); e=m.b['sword']; e.matrix_world=e.matrix_world@S_; m.b['rifle'].matrix_world=m.b['rifle'].matrix_world@M.Diagonal((sc,sc,sc,1))
    C.view_layer.update(); w=p['wp']; pr=lambda v:[round((q:=w2c(C.scene,cam,v)).x,4),round(1-q.y,4)]
    if who=='hound': a,b=gtip(o,p.get('spin',0)>0 or (CUR[0][0] in 'wdf' and CUR[0]!='front')); return dict(head=pr(o['tor']@V((.56,-1.05,3.74))),tip=pr(a),base=pr(b),chest=pr(o['tor']@V((0,-1.3,1.7))),noz=[pr(o['tor']@V(n)) for n in m.noz])
    if who=='golm' and CUR[0] in('aim','rec','front','k2'): return dict(head=pr(o['head']@V((0,-.85,.22))),tip=pr(m.gun[0]),base=pr(m.gun[1]),chest=pr(o['tor']@V((0,-1.2,1.6))),noz=[])
    if who=='graywolf':
        a,b=gtip(o) if CUR[0][:3] in('aim','rec','fro','tal') else (m.b['cleaver'].matrix_world@V((0,-.25,6.2)),m.b['cleaver'].matrix_world@V((0,-.3,.8))); return dict(head=pr(o['head']@V((0,-.92,.28))),tip=pr(a),base=pr(b),chest=pr(o['tor']@V((0,-1.6,1.8))),noz=[])
    if who=='cannon' and not MG: a,b=gtip(o); return dict(head=pr(o['head']@V((0,-.75,.58))),tip=pr(a),base=pr(b),chest=pr(o['tor']@V((0,-.9,1.5))),noz=[])
    h=(m.b[w].matrix_world if w in m.b else o['hnR']); pr=lambda v:[round((q:=w2c(C.scene,cam,v)).x,4),round(1-q.y,4)]
    return dict(head=pr(o['head']@(V((0,-.85,.22)) if who=='golm' else V((0,-.75,.58)))),tip=pr(h@V(m.tip[w])),base=pr(h@V(m.base[w])),chest=pr(o['tor']@V((0,-.9,1.5))),noz=[pr(o['tor']@V(n)) for n in getattr(m,'noz',[])])
_w2c=w2c
def w2c(sc,cm,v):
    q=_w2c(sc,cm,v).copy(); q.x=(q.x*(Wd+2*PAD)-PAD)/Wd; return q
MT={}
CUR=['']
for n,f in FIG.items(): CUR[0]=n; setup(f); MT[n]=put(f['p'],f['yaw'],f['sc'])
json.dump([stag(t,IC)[1] for t in YT],open(f'{out}/stagx.json','w'))
if 0:  # （本当の刃の位置）を細かく記録する
    for k,y,c in(('trail',-74,FIG['f0']),): setup(c); MT[k]=[put(swing(i/8),y,1.38) for i in range(49)]
json.dump(MT,open(f'{out}/{who}{"_mg" if MG else ""}.json','w'))
for n,f in list(FIG.items())[::(-1 if os.environ.get('REV') else 1)]:
    if os.path.exists(f'{out}/{PRE}_{n}.png') and not ONLY: continue
    if ONLY and n not in ONLY: continue
    CUR[0]=n; setup(f); put(f['p'],f['yaw'],f['sc']); C.scene.render.filepath=f'/home/claude/proto/{out}/{PRE}_{n}.png'; bpy.ops.render.render(write_still=True)
