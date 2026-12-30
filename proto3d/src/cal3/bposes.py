import json
# ---- ポーズとカメラ（書き方は src/bfig.py と同じ。単位も前のモデルのまま） ----
_b=open('/home/claude/proto/bfig.py').read();_a=open('/home/claude/proto/anim.py').read();_m=open('/home/claude/proto/mech.py').read()
exec(_m[_m.index('IDLE_C=dict('):_m.index('IDLE_Z=dict(')]);exec(_a[_a.index('def K('):_a.index('def ez(')]);exec(_a[_a.index('STAND_C=K('):_a.index('def ',_a.index('STAND_C=K('))] if 0 else 'STAND_C='+_a[_a.index('STAND_C=K(')+8:].split('\nSTAND_Z')[0].split('\ndef')[0].split('\n#')[0])
STAND_Z=STAND_C;IC=dict(STAND_C,kn=.10);IZ=IC;MG=None;who='cal';ONLY=None
i=_b.index('SIDE=dict(');j=_b.index("elif who=='hound':");exec(_b[i:j])          # 剣とライフルの動き
_o=dict(FIG);k=_b.index("if MG and who=='cal':");MG=1;_e=_b[k:_b.index('reset(); MATS.clear(); PAD',k)].replace('FIG.clear();','pass;');exec(_e)   # マシンガン
# ---- ここから新モデル用の直し ----
def UP(n,**k):FIG[n]=dict(FIG[n],p=dict(FIG[n]['p'],**k))
for n,f in FIG.items():
    p=dict(f['p']);s=p['hr'][0]+p['tr'][0];hd=p['hd']
    if s<0:k=.55;p['hr']=(p['hr'][0]*k,*p['hr'][1:]);p['tr']=(p['tr'][0]*k,*p['tr'][1:])      # のけぞりすぎない
    p['hd']=(max(-16,min(12,hd[0])),*hd[1:]);f['p']=p
for i in range(10):UP(f'f{i}',hL=T(2.15,-.75,-1.0),eL=T(1,-.6,-.1),sn=T(-1,-.55,.05),sf=.15,ws=.8,ph=i*.7)
for i in range(9):UP(f'g{i}',hL=T(2.45,-.45,.15),sn=T(-1,-.25,.08),sf=.15,ws=.8,ph=i*.7)
for i in range(5):UP(f'w{i}',hL=T(2.35,.10,.0),eL=T(1,-.6,-.1),sn=T(-1,.45,.08),sf=.15,ws=.5,ph=i*.4)
for i in range(12):
    for q in('y','gy','my'):UP(f'{q}{i:02d}',ws=[.2,.6,.8,.8,.7,.6,.5,.4,.3,.3,.3,.3][i],ph=i*.6)
# 素手（剣は盾の裏）：剣を抜く前の構え・よろけ・回避
EM=dict(wp='none',hR=T(2.35,1.05,.35),eR=T(1,-.7,-.4),wR=T(0,1,0),uR=T(0,0,1))
def EA(p):a=max(0,p['hR'][2]-.1)/2.1;return dict(p,wp='none',hR=T(2.45+.4*a,1.05-1.2*a,.35+1.3*a),eR=T(1,-.7,-.4))
add('ntalk',dict(IC,**EM,ws=.2),-34);add('nev',dict(FIG['ev']['p'],**EM),-46)
for i in range(12):f=FIG[f'y{i:02d}'];add(f'ny{i:02d}',EA(f['p']),f['yaw'])
UP('dash',wp='none',hR=T(2.75,-.75,.15),eR=T(.7,-1,.2),hL=T(1.75,1.75,.55),eL=T(1,-.3,-.5),sn=T(-.62,1,.10),sf=.05,ws=1.3)
# 盾の裏から剣を抜く
DC=dict(d=7.6,z=4.9,h=9.4,t=7.2,x=-.35,roll=5)
D0=dict(IC,wp='sword',hip=T(0,.1,4.95),hr=T(4,0,-4),tr=T(6,0,6),hd=T(-6,0,8),fR=T(1.3,-1.4,0,30,0),fL=T(-1.4,1.3,0,10,0),hL=T(1.9,1.35,-.55),eL=T(1,-.5,-.6),sn=T(-.50,1,.05),su=T(1.0,.1,.62),sf=0.,eR=T(1,-.35,.35),hR=T(2,1,1),wR=T(0,0,1),uR=T(0,1,0),ws=.4)
for i,(pl,gb,tz) in enumerate(((.42,0,4),(0.,0,8),(.55,1,3),(1.25,1,-4),(2.0,1,-12))):add(f'd{i}',dict(D0,pull=pl,grab=gb,tr=T(6,0,tz),ph=i*.5),-20,DC,1.)
# 締めの正面
_f=open('/home/claude/proto/fronthd.py').read();exec(_a[_a.index('def ez('):_a.index('# 普段の立ち姿')]);I=dict(IDLE_C);exec(_f[_f.index('w=lambda a,b,c,p'):_f.index("   'rf':")]+'}')
def VW(h,z,cz,d,x):return dict(eyeto=((x*.4,-d,cz),(x,0,z)),vh=h/d)
for k,x in(('wn',-.35),('kn',-.2)):
    fr_,yw,v=S[k]
    for i,p in enumerate(fr_):add(f'{k}{i}',dict(p,ws=.4,ph=i*.6),yw,VW(*v,13,x))
FIG['front']['cam']=dict(muz=(1.55,-.50,-.42),lens=22,look=(.05,.42,-.05));FIG['mfront']['cam']=dict(muz=(1.5,-.62,.52),lens=21,look=(.05,.42,.30))
# ---- 足：この向き（左向き）では、右足を前・左足を後ろにしないと、両足が重なって見える（ユーザーの指摘） ----
def SWF(p):
    a,b=p['fR'],p['fL'];return dict(p,fR=T(a[0],*b[1:]),fL=T(b[0],*a[1:]))
ST=dict(hip=T(0,.0,5.38),hr=T(1,0,-4),fR=T(1.50,.55,0,14,0),fL=T(-1.60,-.55,0,34,0))
for n in('talk','ntalk','talkg','mtalk'):
    p=FIG[n]['p'];FIG[n]['p']=dict(p,**ST,tr=T(2,0,p['tr'][2]))
for n in('aim','rec','front','maim','mrec','mfront')+tuple(f'{q}{i:02d}' for q in('y','gy','my','ny') for i in range(12)):FIG[n]['p']=SWF(FIG[n]['p'])
for n in('maim','mrec','mfront'):FIG[n]['p']=dict(FIG[n]['p'],fR=T(1.6,1.35,0,6,0),fL=T(-1.6,-1.45,0,40,0))
for i in range(7):UP(f'kn{i}',hL=T(3.0,.35,.15))
# ==== 絵コンテ CUT01・02（剣）：中割り ====
DLY=dict(hip=0,hr=0,fR=0,fL=0,tr=.8,hd=1.6,hL=1.4,eL=1.4,sn=1.6,hR=1.2,eR=1.2,wR=1.9,uR=1.9,pull=0,pb=0,ws=0,su=1.6,sf=1.6,kn=0)     # 足→腰→胸→腕→剣の順に遅れる（コマ）
def anim(K_,f,fin):
    """K_=[(コマ, ポーズ, 入り方)…]。入り方：o＝はじめ速く・i＝だんだん速く・s＝なめらか"""
    o={}
    for k,v in K_[-1][1].items():
        t=max(K_[0][0],min(fin,f-DLY.get(k,0)*(1 if f<fin else 0)));j=max(0,min(len(K_)-2,sum(x[0]<=t for x in K_)-1));(f0,a,_),(f1,b,e)=K_[j],K_[j+1];q=max(0,min(1,(t-f0)/(f1-f0)));q={'o':1-(1-q)**2.6,'i':q**2.4,'s':q*q*(3-2*q),'l':q}[e];x,y=a.get(k,v),b.get(k,v)
        o[k]=tuple(m+(n-m)*q for m,n in zip(x,y)) if isinstance(v,tuple) else (x+(y-x)*q if isinstance(v,(int,float)) else (y if q>=1 else x))
    return o
C1=dict(d=12.5,z=2.3,h=14.6,t=5.6,x=-.7,roll=-3);YA=-28
b0=dict(FIG['ntalk']['p'],wp='sword',pull=.42,pb=0.,su=T(0,0,1),sf=.35,ws=.2)
gr=dict(b0,hip=T(0,.05,4.95),hr=T(5,0,-2),tr=T(8,0,12),hd=T(-6,0,-4),hL=T(1.75,1.55,-.45),eL=T(1,-.5,-.6),sn=T(-.50,1,.05),su=T(1.0,.1,.62),sf=0.,eR=T(1,-.35,.35),fR=T(1.5,.75,0,12,0),fL=T(-1.6,-.75,0,36,0))
g1=dict(gr,pull=.0,pb=1.,hip=T(0,.05,4.75),tr=T(9,0,15))
g2=dict(g1,pull=2.0,hip=T(0,.0,5.0),tr=T(3,0,-14),hd=T(-2,0,16))
SG=[(0,b0,'s'),(7,gr,'s'),(8,dict(gr,pb=.6),'s'),(10,g1,'o'),(14,dict(g1,hip=T(0,.05,4.62),tr=T(10,0,18)),'s'),(18,g2,'i')]
def ph(p,**k):q={a:b for a,b in p.items() if a not in('pull','pb','grab')};return dict(q,**k)
s0=ph(g2,hR=T(2.35,.75,4.1),eR=T(1,-.4,-.1),wR=T(.35,-.25,1),uR=T(1,0,0))
s1=ph(s0,hip=T(0,.0,4.15),hr=T(12,0,-10),tr=T(14,0,4),hd=T(-16,0,4),fR=T(1.45,1.45,0,8,0),fL=T(-1.6,-1.75,.05,34,18),hL=T(2.65,.75,.15),eL=T(1,-.6,-.2),sn=T(-.80,.80,.08),su=T(0,0,1),sf=.15,hR=T(3.05,.45,.55),eR=T(.8,-1,.1),wR=T(.90,.42,-.22),uR=T(0,.3,1),ws=.5)
s2=dict(s1,hip=T(0,-.15,3.78),hr=T(15,0,-12),tr=T(17,0,2),hR=T(3.10,.25,.50),ws=.7)
s3=dict(s2,hip=T(0,1.0,4.35),hr=T(27,0,-6),tr=T(14,0,4),hd=T(-34,0,4),fR=T(1.15,1.75,.95,6,4),fL=T(-1.05,-3.55,.35,8,52),hL=T(2.70,.55,.45),hR=T(3.10,.05,1.05),wR=T(.95,.22,-.02),ws=1.3)
s4=dict(s3,hip=T(0,.8,5.15),hr=T(27,0,-6),fR=T(1.10,1.15,2.15,6,24),fL=T(-1.00,-3.95,1.75,8,64),ws=1.5)
SS=[(18,s0,'l'),(24,s1,'o'),(36,s2,'s'),(39,s3,'i'),(43,s4,'o')]
KA=[0,2,4,6,7,8,9,10,12,14,15,16,17,18]
for f in KA:add(f'k{f:02d}',dict(anim(SG,f,99 if f<18 else f),wp='sword',grab=1 if f>=10 else 0,ph=f*.25),YA,C1)
KB=[19,20,21,22,24,27,30,33,36,37,38,39,40,41]
for f in KB:add(f'k{f:02d}',dict(anim(SS,f,99),wp='sword',ph=f*.25),YA,C1)
import random as _r
for i in range(6):   # 滑空：風でふるえる
    q=_r.Random(i);w=lambda v,a:T(*[x+q.uniform(-a,a) for x in v]);add(f'l{i}',dict(s4,hip=w(s4['hip'],.05),tr=w(s4['tr'],1.2),hL=w(s4['hL'],.04),hR=w(s4['hR'],.06),wR=w(s4['wR'],.03),wp='sword',ph=i*1.05),YA,C1)
# CUT02 すれ違い斬り（真横に近いカメラ）
C2=dict(d=17,z=2.6,h=15.6,t=6.40,x=-.4);YB=-78
r0=dict(s4,ed=1.,hip=T(0,.7,4.75),tr=T(12,0,-44),hr=T(20,0,-14),hd=T(-26,0,50),fR=T(1.15,1.25,1.75,6,22),fL=T(-1.05,-4.05,1.35,8,62),hR=T(2.75,-1.15,1.75),wR=T(.62,-.75,.22),uR=T(0,0,1),hL=T(2.1,1.35,.4),sn=T(-.85,.75,.1))
r1=dict(r0,hip=T(0,1.0,4.35),tr=T(12,0,-20),hd=T(-24,0,26),fR=T(1.25,3.05,.35,6,-16),hR=T(3.0,1.2,1.85),wR=T(.98,.18,.10),hL=T(2.4,.4,.2),fL=T(-1.10,-3.55,.40,8,48))
r2=dict(r1,hip=T(0,1.25,3.80),hr=T(18,0,4),tr=T(12,0,22),hd=T(-22,0,-16),hR=T(1.6,2.95,1.75),wR=T(.10,1,.05),hL=T(2.55,-.35,.1),sn=T(-1,-.1,.1),fR=T(1.35,2.75,0,6,0),fL=T(-1.20,-3.25,0,12,36))
r3=dict(r2,hip=T(0,1.20,3.50),hr=T(14,0,16),tr=T(9,0,44),hd=T(-16,0,-36),hR=T(-.55,2.75,1.75),eR=T(1,.3,-.3),wR=T(-.88,.45,.12),hL=T(2.6,-.8,.2),fR=T(1.45,2.65,0,4,0),fL=T(-1.35,-3.50,0,18,32))
r4=dict(r3,hip=T(0,.85,3.30),hr=T(2,0,20),tr=T(6,0,40),hd=T(-6,0,-34),fR=T(1.50,2.35,0,4,0),fL=T(-1.50,-3.85,0,24,30),hR=T(-.35,2.5,1.45),wR=T(-.95,.20,.02),ws=.9)
r5=dict(r4,ed=0.,hip=T(0,.10,4.15),hr=T(6,0,14),tr=T(6,0,14),hd=T(-10,0,-10),hR=T(2.75,1.0,.55),eR=T(.8,-1,0),wR=T(.55,.75,-.35),uR=T(0,.4,1),hL=T(2.4,.4,.1),sn=T(-1,.45,.05),fR=T(1.55,1.75,0,8,0),fL=T(-1.55,-3.75,0,28,20),ws=.3)
SQ_=[(0,r0,'s'),(4,dict(r0,tr=T(13,0,-50),hR=T(2.6,-1.35,1.85)),'s'),(5.6,r1,'i'),(6.8,r2,'l'),(8.6,r3,'o'),(14,r4,'o'),(19,dict(r4,hip=T(0,.75,3.38)),'s'),(30,r5,'s')]
for f in(0,2,4,5,6,7,8,9,10,12,14,17,20,22,24,26,28,30,33):add(f'q{f:02d}',dict(anim(SQ_,f,40),wp='sword',ph=f*.3),YB,C2)

# ==== 絵コンテ CUT03（マシンガン）：点火 → 飛び出す → 滑空しながら銃を振り下ろす → 連射 ====
def MGp(p,**k):return dict({a:b for a,b in p.items() if a not in('pull','pb','grab','sw_')},wp='mg',**k)
C3=dict(d=12.5,z=2.3,h=14.6,t=5.6,x=-.7,roll=-3);Y3=-34
n0=MGp(FIG['mtalk']['p'],ws=.2)
n1=dict(n0,hip=T(0,-.10,4.45),hr=T(9,0,-6),tr=T(12,0,-2),hd=T(-16,0,4),fR=T(1.5,1.30,0,8,0),fL=T(-1.6,-1.55,.05,34,16),hR=T(1.10,1.0,.55),wR=T(.10,1,.12),hL=T(2.75,.20,.25),sn=T(-1,-.25,.08),sf=.15,ws=.5)
n2=dict(n1,hip=T(0,-.25,4.05),hr=T(13,0,-8),tr=T(15,0,-2),hR=T(1.10,.90,.45),wR=T(.10,1,.18),hL=T(2.75,-.10,.30),sn=T(-1,-.45,.08),ws=.7)
n3=dict(n2,hip=T(0,.9,4.60),hr=T(25,0,-4),tr=T(12,0,4),hd=T(-31,0,2),fR=T(1.15,1.75,.95,6,4),fL=T(-1.05,-3.55,.35,8,52),hR=T(1.15,.95,.75),wR=T(.10,1,.50),hL=T(2.80,-.55,.45),sn=T(-1,-.75,.10),ws=1.3)
n4=dict(n3,hip=T(0,.8,5.20),hr=T(26,0,-4),fR=T(1.10,1.15,2.10,6,24),fL=T(-1.00,-3.95,1.70,8,64),ws=1.5)
for f in(0,3,5,7,9,11,13,14,15,16,18):add(f'u{f:02d}',dict(anim([(0,n0,'s'),(7,n1,'s'),(13,n2,'s'),(15,n3,'i'),(18,n4,'o')],f,99),ph=f*.25),Y3,C3)
C4=dict(d=15,z=2.5,h=14.4,t=5.6,x=-.5,roll=-3);Y4=-50
v0=dict(n4,hip=T(0,.5,5.15),hr=T(21,0,-10),tr=T(9,0,-14),hd=T(-24,0,20),fR=T(1.15,1.05,1.95,6,24),fL=T(-1.10,-4.05,1.60,10,64),hR=T(2.35,.75,2.35),eR=T(1,-.6,-.5),wR=T(.30,.45,1),uR=T(0,-1,.4),hL=T(2.90,-.90,.55),eL=T(1,-.6,-.2),sn=T(-.85,-1,.12),sf=.15,ws=1.3)
v1=dict(v0,tr=T(8,0,-20),hd=T(-24,0,26),hR=T(2.45,.50,2.65),wR=T(.35,.15,1))
# 着地して、右ひざを前に踏みこみ、左足を後ろへまっすぐ伸ばす（座らない・ひざをつかない）。右肩を前に出し、銃を肩の高さで前へ突き出す。顔は敵のほうを向く
GZ=float(os.environ.get('GZ','.16'))
v2=dict(v0,hip=T(0,.35,3.70),hr=T(14,0,10),tr=T(12,0,26),hd=T(-24,0,-13),fR=T(1.35,3.05,.0,4,-4),fL=T(-1.35,-4.45,.05,20,30),hR=T(2.30,3.02,2.30),eR=T(.8,-.3,-1),wR=T(.10,1,.34),uR=T(-.1,-.3,1),hL=T(3.0,-1.0,.45),eL=T(1,-.6,-.2),sn=T(-.90,.35,.10),ws=1.4)
v3=dict(v2,hip=T(0,.45,3.90),hr=T(13,0,10),tr=T(10,0,24),hd=T(-22,0,-12),wR=T(.10,1,GZ),ws=1.)
for f in(0,3,6,8,9,10,11,12,13,14,16,18,21,24):add(f'v{f:02d}',dict(anim([(0,v0,'s'),(6,v1,'s'),(12,v2,'i'),(20,v3,'o')],f,99),ph=f*.3),Y4,C4)
for i in range(6):     # 連射：1発ごとに銃がまっすぐ後ろへ下がり、肩・胴・頭がおくれてついてくる（銃口の向きは変えない）
    q=_r.Random(20+i);k=(1,.35,.9,.25,1,.4)[i];w=lambda v,a:T(*[x+q.uniform(-a,a) for x in v]);tx=-2.5*k;add(f't{i}',dict(v3,hip=w((0,.45-.12*k,3.90),.02),tr=T(10+tx,0,24-3*k),hd=w((-22+2*k,0,-12+3*k),.5),hR=w((2.30-.03*k,3.02-.42*k,2.30),.012),wR=T(.10,1,GZ+tx*.0175*1.1),hL=w(v3['hL'],.05),ph=i*1.05,ws=1.1),Y4,C4)
# ---- マシンガン（2026-12-27 両手持ち）：盾を地面に突き立てて手を離し（a）、左手で前の握りをにぎって（p）、腰を据えて撃つ（g） ----
def PL(z,t=0,x=1.95,y=-1.25,yw=-16):      # 盾の場所：根もとの高さ・かたむき（地面に立てたときは z=.62）
    c,s_=math.cos(math.radians(yw/2)),math.sin(math.radians(yw/2));a,b=math.cos(math.radians(t/2)),math.sin(math.radians(t/2));return[x,z,y,b*c,s_*a,-b*s_,c*a]
GM=dict(d=15,z=4.6,h=14.2,t=5.4,x=.0,roll=0);GY=float(os.environ.get('GY','-52'))
LS=dict(fL=T(-1.4,2.55,0,8,0),fR=T(1.55,-2.55,.0,30,7))      # 左足を前、右足を後ろに開いて受ける
q0=MGp(FIG['mtalk']['p'],ws=.4);q0.update(LS,hip=T(0,.1,4.75),hr=T(4,0,-6),tr=T(4,0,-6),hd=T(-8,0,10),hR=T(1.75,.95,1.1),eR=T(1,-.5,-.6),wR=T(.05,1,.35),uR=T(0,-.3,1),hL=T(2.6,-.2,1.35),eL=T(1,-.5,-.4),sn=T(-1,.25,.10),sf=0.)
q1=dict(q0,hip=T(0,.1,4.35),hr=T(9,0,-10),tr=T(10,-6,-12),hd=T(-16,0,20),hL=T(2.75,-.35,-1.35),eL=T(1,-.8,.2))      # 真下へ突き下ろす
# 手首・ひじの曲がりが自然になる所を計算で探した値（右の手首0度・左の手首1度）。銃床は右の肩、左手は前の縦の握り
GH=dict(hR=T(1.1,1.083,1.787),wR=T(-.45,1,.339),uR=T(.345,0,1),eR=T(.518,-.163,-1.604),eL2=T(1.42,1.625,-2.114),two=1.,sl2=.06,sa=25.,sb=-35.)
m2=dict(q1,**GH);m2.update(hip=T(0,.2,4.52),hr=T(9,0,-10),tr=T(13,0,-14),hd=T(-20,0,21),hL=T(2.0,1.5,.9),ws=1.2);m2.update(fL=T(-1.4,2.55,0,8,0),fR=T(1.55,-2.55,.0,30,7))
PG=PL(.62,5)
def AD(n,p,gr,yw=-50,c=GM):add(n,p,yw,c);FIG[n]['gr']=gr
FN=[(0,q0,'s'),(4,dict(q0,hip=T(0,.05,4.95),hL=T(2.7,-.1,2.3),tr=T(0,4,-2)),'s'),(8,q1,'i')]
for i,f in enumerate((0,3,5,7,8)):AD(f'p0{i}',dict(anim(FN,f,8),wp='mg',ph=f*.3),None)
qf=dict(q1,**{k:GH[k] for k in('eL2','sl2')},sa=0.,sb=0.);AD('p05',dict(qf,two=0.),PG)
_mx=lambda a,b,t:{k:(tuple(x+(y-x)*t for x,y in zip(a[k],b[k])) if isinstance(b[k],tuple) else b[k] if isinstance(b[k],str) else a.get(k,b[k])+(b[k]-a.get(k,b[k]))*t) for k in b}
for i,t in enumerate((.3,.62,.88,1.)):AD(f'p0{6+i}',dict(_mx(dict(qf,two=0.),m2,t),ph=2+i*.4),PG)
CM=dict(d=9.2,z=5.8,h=8.6,t=7.4,x=-.15,roll=0)      # 寄り。銃口は画面の上で水平にする（上や下を向いて見えないように、カメラの高さを決めた）
for i in range(6):     # 1発ごとに銃が肩へ下がり、胴と頭が少しおくれて受ける
    q=_r.Random(120+i);k=(1,.35,.85,.25,1,.4)[i];tx=-1.6*k;p=dict(m2,hip=T(q.uniform(-.02,.02),.2-.12*k,4.52),tr=T(13+tx,0,-14+1.2*k),hd=T(-20+1.6*k,0,21-1.5*k),hR=T(1.1,1.083-.16*k,1.787),ph=i*1.05);AD(f'g{i+20}',p,PG)
    if i<4:AD(f'r{i}',p,PG,-46,CM)
# ==== 絵コンテ CUT05・06（ライフル）：ひざ立ち → 精密照準 → 発砲 ====
def RFp(p,**k):return dict({a:b for a,b in p.items() if a not in('pull','pb','grab','sw_')},wp='rifle',**k)
C5=dict(d=15,z=2.9,h=14.8,t=5.75,x=-.7,roll=-1);Y5=-52
KN=dict(hip=T(0,.10,5.02),hr=T(3,0,-14),fR=T(1.50,1.75,0,8,0),fL=T(-1.70,-1.85,0,42,8))     # 立ち撃ち：右足を前、左足を後ろに開いて受ける
RZ=float(os.environ.get('RZ','-.085'))
o0=RFp(FIG['talkg']['p'],ws=.2)
o1=dict(o0,hip=T(0,.10,5.12),hr=T(6,0,-10),tr=T(8,0,4),hd=T(-10,0,-2),fR=T(1.45,1.45,.45,8,-12),fL=T(-1.62,-1.20,0,38,14),hR=T(1.75,1.20,.75),eR=T(1,-.4,-.6),wR=T(.18,1,-.30),uR=T(-.1,-.2,1),hL=T(2.85,-.35,.40),eL=T(1,-.5,-.3),sn=T(-.85,-1,.12),su=T(0,.12,1),sf=.15,ws=.7)     # 右足を大きく踏み出す
o2=dict(o1,**KN);o2.update(hip=T(0,.05,4.82),tr=T(11,0,12),hd=T(-12,0,-6),hR=T(2.05,1.45,.95),wR=T(.25,1,-.20),hL=T(2.95,-.8,.40),sn=T(-.75,-1,.15),ws=1.1)      # 足が着いて、少し沈む
o3=dict(o2,**KN);o3.update(tr=T(6,0,28),hd=T(-8,1,-20),hR=T(2.25,1.85,1.85),wR=T(.36,1,.05),hL=T(2.95,-1.0,.45),ws=.7)     # 銃を肩へ
o4=dict(o3,hip=T(0,.25,4.95),hr=T(3,0,-6),tr=T(8,0,50),hd=T(-12,4,-42),hR=T(3.62,2.30,2.05),eR=T(1,-.3,-.7),wR=T(.97,1,RZ),hL=T(2.75,-1.55,.60),sn=T(-.60,-1,.15),ws=.9)     # 左肩を引いて、右腕でライフルを前へ突き出す
for f in(0,3,6,8,9,10,11,12,14,16,18,20,22,24,27,30):add(f'o{f:02d}',dict(anim([(0,o0,'s'),(9,o1,'i'),(13,o2,'l'),(22,o3,'s'),(30,o4,'o')],f,99),ph=f*.2),Y5,C5)
# 発砲：弾が出るコマ（j0）は銃をまっすぐ後ろへ。弾が抜けたあとで、銃口が少しはねて戻る
for i,(k,u)in enumerate(((1,0),(.95,.5),(.7,1),(.45,.8),(.2,.4),(0,0))):add(f'j{i}',dict(o4,hip=T(0,.25-.26*k,4.95-.06*k),tr=T(8-5*k,0,50-5*k),hd=T(-12+4*k,4,-42+4*k),hR=T(3.62-.30*k,2.30-.36*k,2.05+.06*u),wR=T(.97-.10*k,1,RZ-.056*k+.09*u),ph=6+i*.5,ws=.6+1.2*k),Y5,C5)
C6=dict(d=9,z=8.9,h=3.3,t=9.05,x=-.35,roll=-2)
for i in range(3):add(f'i{i}',dict(o4,hd=T(-6-6*i/2,4,-34-6*i/2),ph=i*.6),(-24,-26,-28)[i],C6)     # 照準の前の、顔のアップ
# ==== 必殺技：盾の体当たり → 抜刀 → 三連斬り → 突き刺し → 引き抜き → 飛び越え（どれも真横に近い同じカメラ） ====
C7=dict(d=17,z=2.8,h=15.4,t=6.33,x=-.4);Y7=-74
LG=dict(fR=T(1.35,2.35,0,6,0),fL=T(-1.45,-3.05,0,24,28))      # 踏みこみの足（腰は落としすぎない）
def NW(p,**k):return dict({a:b for a,b in p.items() if a not in('pull','pb','grab')},**k)
z0=NW(s4,wp='none',hip=T(0,.8,5.1),hr=T(24,0,-16),tr=T(8,0,-34),hd=T(-24,0,44),hL=T(1.2,2.55,2.45),eL=T(1,-.3,-.5),sn=T(-.62,.72,.38),su=T(.1,-.45,.88),sf=0.,hR=T(2.7,-1.35,.35),eR=T(.8,-1,.2),wR=T(0,1,0),uR=T(0,0,1),ws=1.4)
z1=dict(z0,hip=T(0,1.5,4.75),hr=T(20,0,-20),tr=T(13,0,-40),hd=T(-22,0,52),hL=T(1.35,2.95,2.60),fR=T(1.25,3.0,.3,6,-14),fL=T(-1.1,-3.3,.35,8,52),ws=1.6)       # 当たる瞬間：盾を押し出す
z2=dict(z1,hip=T(0,.2,4.75),hr=T(5,0,-8),tr=T(7,0,-14),hd=T(-9,0,20),hL=T(1.7,2.2,.6),**LG,ws=.7)
for i in range(3):q=_r.Random(60+i);add(f'z{i:02d}',dict(z0,hip=T(q.uniform(-.05,.05),.8,5.1+q.uniform(-.05,.05)),ph=i),Y7,C7)
# 正面から見た体当たり：盾を前に、背中の噴射で地面すれすれを飛んでくる
FF=dict(d=10,z=2.2,h=13.8,t=5.9,x=.2,roll=5)
for i in range(4):q=_r.Random(80+i);add(f'zf{i}',dict(z0,hip=T(q.uniform(-.05,.05),.8,4.9+q.uniform(-.05,.05)),hr=T(17,0,-6),tr=T(5,0,-10),hd=T(-19,0,14),hL=T(2.95,1.75,.15),sn=T(-.10,1,.16),su=T(-.12,-.2,1),ph=i),-6,FF)
for i,p in((3,z1),(4,dict(z1,hip=T(0,1.7,4.7),tr=T(15,0,-42)))):add(f'z{i:02d}',dict(p,ph=i),Y7,C7)
zg=dict(z2,wp='sword',pull=.42,pb=0.,hL=T(1.75,1.55,-.45),eL=T(1,-.5,-.6),sn=T(-.50,1,.05),su=T(1.0,.1,.62),sf=0.,eR=T(1,-.35,.35),hR=T(2.7,-.6,.4),tr=T(8,0,10),hd=T(-9,0,-4))
zh=dict(zg,pull=.0,pb=1.,tr=T(9,0,14));zi=dict(zh,pull=2.0,tr=T(3,0,-14),hd=T(-3,0,16))
ZG=[(0,dict(zg,**{a:z2[a] for a in('hL','sn','su','tr','hd')}),'s'),(4,zg,'s'),(6,zh,'o'),(8,zh,'s'),(12,zi,'i')]
for f in(0,2,4,6,8,10,11,12):add(f'c{f:02d}',dict(anim(ZG,f,99 if f<12 else f),wp='sword',grab=1 if f>=6 else 0,ph=f*.25),Y7,C7)
xr=NW(zi,wp='sword',hip=T(0,.1,4.6),hr=T(8,0,-10),tr=T(9,0,-26),hd=T(-12,0,34),hR=T(3.0,-1.05,.35),eR=T(.8,-1,.1),wR=T(.35,-.85,-.35),uR=T(1,0,0),hL=T(2.2,1.6,.3),eL=T(1,-.6,-.2),sn=T(-.85,.75,.08),su=T(0,0,1),sf=.15,ws=.6)      # 剣を後ろに構える
xu=dict(xr,hR=T(2.35,.75,4.1),wR=T(.35,-.25,1),tr=T(2,0,-10),hd=T(-4,0,14))
for f in(13,15,17,19,22):add(f'c{f:02d}',dict(anim([(12,xu,'s'),(14,xu,'s'),(21,xr,'o')],f,22),wp='sword',ph=f*.25),Y7,C7)
xr['ed']=0.
xb=dict(xr,hip=T(0,.9,4.5),hr=T(12,0,-2),tr=T(6,0,8),hd=T(-12,0,-4),hR=T(1.9,2.75,1.25),eR=T(1,-.4,-.4),wR=T(.05,1,.05),hL=T(2.6,-.2,.2),sn=T(-1,-.1,.1),ws=1.2)
xb=dict(xb,fR=T(1.35,2.5,0,6,0))
xc=dict(xb,hip=T(0,1.15,4.95),fR=T(1.35,2.85,.55,6,14),fL=T(-1.45,-2.9,.05,22,34),hr=T(3,0,4),tr=T(-4,0,24),hd=T(4,0,-22),hR=T(1.5,1.35,4.0),wR=T(.1,-.75,.75),hL=T(2.7,-.7,.1))
xd=dict(xc,hip=T(0,1.95,4.25),fR=T(1.35,3.35,0,6,0),fL=T(-1.45,-2.75,.10,20,38),hr=T(14,0,4),tr=T(12,0,20),hd=T(-18,0,-18),hR=T(1.4,3.0,1.75),wR=T(-.05,1,.05),ws=1.3)
xe=dict(xd,hip=T(0,2.05,4.0),hr=T(16,0,8),tr=T(16,0,34),hd=T(-22,0,-32),hR=T(.7,2.35,.05),wR=T(-.45,.45,-.80),hL=T(2.75,-.9,.35))
# 三太刀目：斬り下ろした剣が左の腰へ流れた勢いのまま、返す刀で左から右へ横なぎ（胴をひねり戻さないので、向きが飛ばない）
xf=dict(xe,hip=T(0,1.75,4.15),fL=T(-1.5,-2.0,.05,26,22),hr=T(12,0,10),tr=T(12,0,44),hd=T(-18,0,-44),hR=T(-.35,2.05,.95),eR=T(1,.1,-.4),wR=T(-1,.05,-.12),uR=T(-.1,0,1),hL=T(2.75,-1.0,.3),ed=1.)
xg=dict(xf,hip=T(0,2.45,4.2),fL=T(-1.4,-1.75,.10,20,34),hr=T(13,0,2),tr=T(9,0,28),hd=T(-18,0,-22),hR=T(1.2,3.0,1.80),eR=T(1,-.2,-.4),wR=T(.12,1,.05),uR=T(-.2,0,1),hL=T(2.75,-1.15,.2),ws=1.4)
xi=dict(xg,hip=T(0,2.5,4.3),hr=T(10,0,0),tr=T(4,0,24),hd=T(-10,0,-18),hR=T(2.7,2.2,3.0),eR=T(1,-.5,-.3),wR=T(1,.55,.45),uR=T(-.4,0,1),hL=T(2.8,-1.45,.2),ws=1.6)      # 刃が相手を抜けて、右へ
xh=dict(xi,hip=T(0,2.2,4.55),hr=T(7,0,-2),tr=T(-1,0,22),hd=T(-4,0,-16),hR=T(2.55,.65,4.2),eR=T(1,-.5,-.1),wR=T(.45,-.85,.72),uR=T(-.8,-.1,.4),hL=T(2.8,-1.55,.0),ws=1.2)      # 斜め上へ振り抜く
XQ=[(0,xr,'s'),(2,xb,'i'),(6,xc,'o'),(8,xc,'s'),(10,xd,'i'),(13,xe,'o'),(18,xf,'s'),(20,xg,'i'),(22,xi,'l'),(25,xh,'o')]
XF=[0,1,2,2.5,3,3.4,3.8,4.4,5,6,7.5,9,10,10.6,11,11.35,11.7,12.1,12.6,13.4,14.5,16,17.5,19,20,20.6,21,21.4,21.9,22.5,23.2,24,25,26]      # 当たる前後はコマを細かく
for i,f in enumerate(XF):add(f'x{i:02d}',dict(anim(XQ,f,27),wp='sword',ph=f*.3),Y7,C7)
e0=dict(xr,hip=T(0,-.1,4.45),hr=T(12,0,-12),tr=T(10,0,-34),hd=T(-18,0,44),hR=T(2.75,-1.25,1.05),eR=T(.9,-1,.3),wR=T(-.55,1,.02),uR=T(0,0,1),hL=T(1.7,2.1,.7),sn=T(-.75,.8,.05),ws=.8)      # 突きの構え：剣を引いて、切っ先を敵へ
e1=dict(e0,hip=T(0,.8,4.95),hr=T(24,0,-12),hd=T(-28,0,44),fR=T(1.10,1.25,1.95,6,22),fL=T(-1.00,-3.95,1.60,8,64),ws=1.5)
e2=dict(e1,hip=T(0,1.7,4.25),hr=T(17,0,-4),tr=T(9,0,46),hd=T(-22,0,-38),hR=T(3.20,2.35,2.45),eR=T(1,-.3,-.7),wR=T(.86,1,.50),hL=T(2.75,-1.45,.6),eL=T(1,-.6,-.2),sn=T(-.6,-1,.15),fR=T(1.35,3.15,0,6,0),fL=T(-1.35,-2.85,0,18,36),ws=1.6)      # 右腕を伸ばしきって突き刺す
e3=dict(e2,hip=T(0,.2,4.75),hr=T(3,0,-6),tr=T(3,0,30),hd=T(-6,0,-22),hR=T(3.2,2.15,1.55),wR=T(.62,1,.06),hL=T(2.7,-.9,.3),fR=T(1.45,2.0,0,8,0),fL=T(-1.6,-2.5,0,34,14),ws=.8)      # 引き抜いて残心
for f in(0,2,4,6,8,11,13,14,15,16):add(f'e{f:02d}',dict(anim([(0,xh,'s'),(8,e0,'s'),(12,e1,'i'),(16,e1,'s')],f,16),wp='sword',ph=f*.3),Y7,C7)
add('e17',dict(anim([(0,e1,'s'),(10,e2,'l')],6,99),wp='sword',ph=5),Y7,C7)
for i in range(4):q=_r.Random(80+i);w=lambda v,a:T(*[a_+q.uniform(-a,a) for a_ in v]);add(f'e{20+i}',dict(e2,hip=w(e2['hip'],.035),tr=w(e2['tr'],.8),hd=w(e2['hd'],1),hR=w(e2['hR'],.03),wp='sword',ph=i*1.05),Y7,C7)
for f in(2,4,7,10):add(f'e{30+f}',dict(anim([(0,e2,'s'),(8,e3,'o')],f,10),wp='sword',ph=f*.3),Y7,C7)
h0=dict(e3,hip=T(0,.1,4.2),hr=T(12,0,-8),tr=T(12,0,4),hd=T(-16,0,0),hR=T(3.05,.45,.55),eR=T(.8,-1,.1),wR=T(.90,.42,-.22),uR=T(0,.3,1),ws=.9)
h1=dict(h0,hip=T(0,.8,5.3),hr=T(28,0,-8),hd=T(-34,0,2),fR=T(1.10,1.0,2.1,6,30),fL=T(-1.00,-3.9,1.5,8,66),hR=T(3.0,-.7,.5),wR=T(.6,-.7,-.2),ws=1.6)
for f in(3,6,9,10,11,12,13):add(f'h{f:02d}',dict(anim([(0,e3,'s'),(8,h0,'s'),(11,h1,'i')],f,13),wp='sword',ph=f*.3),Y7,C7)
# ==== 必殺技の締め（2026-12-30）：盾を投げ捨てる（t）→ 両手で脇構え・噴射（b）→ 一刀で駆け抜ける（s）→ 背を向けて残心（m、正面） ====
_j=json.load(open('/home/claude/cal3d/tfix.json')) if os.path.exists('/home/claude/cal3d/tfix.json') else {}
KT={}
def tk(n,p):KT[n]=p;return dict(p,**{k:(tuple(v) if isinstance(v,list) else v) for k,v in _j.get(n,{}).items()})
t0=dict(xh,ed=0.)
t1=dict(t0,hip=T(0,.6,4.45),**LG,hr=T(10,0,2),tr=T(9,0,30),hd=T(-14,0,-26),hL=T(.75,2.25,1.15),eL=T(1,-.3,-.5),sn=T(-.10,1,.10),su=T(0,0,1),sf=.1,hR=T(2.95,-.1,.45),eR=T(.8,-1,.1),wR=T(.75,-.35,-.45),ws=.9)      # 盾を体の前へ引きつける
t2=dict(t1,hip=T(0,.4,4.65),hr=T(4,0,-4),tr=T(0,0,-26),hd=T(-4,0,24),hL=T(3.15,-.55,.35),eL=T(1,-.6,-.1),sn=T(-1,-.35,.10),hR=T(2.75,.3,.75),wR=T(.45,.75,.10),ws=1.4)      # 左へ振りはらって、盾を放す
_tw=dict(two=1.,ss=1.,sl2=.06,sa=20.,sb=-35.,wp='sword',ed=0.)
t3=tk('t3',dict(t2,**_tw,hip=T(0,.35,4.70),hr=T(4,0,-6),tr=T(3,0,-4),hd=T(-6,0,4),hR=T(.95,2.15,.75),eR=T(1,-.5,-.6),eL2=T(1,-.4,-.7),wR=T(-.05,.42,.95),ws=.7))      # 体の前で両手でにぎる
t4=tk('t4',dict(t3,hip=T(0,.05,4.30),hr=T(13,0,-12),tr=T(11,0,30),hd=T(-19,0,-28),hR=T(-.55,1.75,.05),eR=T(.7,-.1,-.8),eL2=T(1,-.8,-.2),wR=T(-.72,-.70,-.10),ws=.9))      # 脇構え：切っ先を後ろへ
t5=tk('t5',dict(t4,hip=T(0,-.1,3.95),hr=T(18,0,-14),tr=T(14,0,36),hd=T(-26,0,-34),ws=1.5))      # 噴射をこらえて、さらに沈む
TQ=[(0,t0,'s'),(5,t1,'s'),(9,t2,'i')]
for f in(0,2,3,4,5,6,7,8,9):add(f't{f:02d}',dict(anim(TQ,f,9),wp='sword',ph=f*.3),Y7,C7)
TR_=[(9,dict(t2,two=0.,ss=0.,eL2=t3['eL2'],sl2=.06,sa=20.,sb=-35.),'s'),(15,t3,'s'),(17,t3,'s'),(24,t4,'s')]
def _nl(p):return dict(p,two=max(.001,min(1.,p['two'])))
for f in(10,11,12,13,14,15,16,17,18,19,20,21,22,24):add(f't{f:02d}',dict(_nl(anim(TR_,f,24)),wp='sword',ph=f*.3),Y7,C7)
CB=dict(d=11,z=2.0,h=13.0,t=5.3,x=-.5,roll=-3);YB_=-52      # 低いカメラで、噴射する姿を見上げる
for i in range(8):q=_r.Random(200+i);k=min(1,i/3);w=lambda v,a:T(*[x+q.uniform(-a,a) for x in v]);_b=_mx(t4,t5,k*k*(3-2*k));add(f'b{i}',dict(_b,hip=w(_b['hip'],.025*k),tr=w(_b['tr'],.5*k),wp='sword',ph=i*1.05),YB_,CB)
u1=tk('u1',dict(t5,hip=T(0,.8,4.75),hr=T(25,0,-10),tr=T(9,0,34),hd=T(-31,0,-32),fR=T(1.10,1.25,1.75,6,22),fL=T(-1.00,-3.95,1.45,8,64),ws=1.6))      # 地面すれすれを飛ぶ
u2=tk('u2',dict(u1,hip=T(0,1.4,4.35),hr=T(18,0,-2),tr=T(10,0,10),hd=T(-24,0,-10),fR=T(1.30,3.0,.35,6,-14),fL=T(-1.2,-3.2,.35,10,50),hR=T(.25,2.60,1.20),eR=T(1,-.1,-.7),eL2=T(1,-.5,-.6),wR=T(-.75,.90,.02),ws=1.7))
u3=tk('u3',dict(u2,hip=T(0,1.9,4.0),hr=T(14,0,2),tr=T(9,0,-14),hd=T(-20,0,16),fR=T(1.35,3.15,0,6,0),fL=T(-1.4,-2.95,0,20,36),hR=T(1.25,2.50,1.35),eR=T(1,-.4,-.5),eL2=T(1,-.1,-.8),wR=T(.55,1,.08)))
u4=tk('u4',dict(u3,hip=T(0,1.9,3.85),hr=T(11,0,-4),tr=T(6,0,-36),hd=T(-15,0,34),hR=T(1.95,1.85,1.55),wR=T(1,.12,.22),ws=1.3))
UQ=[(0,u1,'s'),(2,u1,'s'),(4.2,u2,'i'),(5.4,u3,'l'),(8,u4,'o')]
for i,f in enumerate((0,1,2,2.8,3.4,4,4.6,5.2,6,7,8)):add(f's{i:02d}',dict(anim(UQ,f,9),wp='sword',ph=f*.5),Y7,C7)
u5=tk('u5',dict(u4,tr=T(6,0,-8),hd=T(-10,0,6),hR=T(2.0,1.9,1.55),wR=T(1,.10,.36)))
CZ=dict(d=9.5,z=3.3,h=9.6,t=5.6,x=.0,roll=3)
for i in range(6):q=i/5;add(f'm{i}',dict(u5,hip=T(0,1.7+.2*(1-q),3.78+.12*(1-q)),tr=T(6+4*(1-q),0,-8-8*(1-q)),hd=T(-9-5*(1-q),0,4+8*(1-q)),wp='sword',ws=1.4-.9*q,ph=i*.8),-22,CZ)
for i in range(3):add(f'B{i}',dict(t5,hd=T(-22-2*i,0,-30),wp='sword',ph=i*.7,ws=1.2),(-26,-27.5,-29)[i],dict(hd=(-.6,-9,-1.1,-.35,0,-.15,.36),roll=-5))      # 目のアップ
# 最初の飛び出しの前：盾を前に出して腰を落とし、噴射をためる
a0=dict(FIG['ntalk']['p']);a1=dict(a0,hip=T(0,-.05,4.30),hr=T(13,0,-6),tr=T(12,0,-18),hd=T(-22,0,16),fR=T(1.55,1.75,0,4,0),fL=T(-1.6,-2.15,0,36,24),hL=T(1.95,1.95,.55),eL=T(1,-.35,-.5),sn=T(-.45,1,.10),sf=.05,hR=T(2.75,-.65,.25),eR=T(.8,-1,.2),ws=1.3)
a2=dict(a1,hip=T(0,-.10,4.10),hr=T(16,0,-6),ws=1.6)
for i,f in enumerate((0,2,4,6,8,10)):add(f'a{i}',dict(anim([(0,a0,'s'),(8,a1,'s'),(12,a2,'s')],f,10),wp='none',ph=f*.3),-34)
for i in(6,7):q=_r.Random(300+i);add(f'a{i}',dict(a2,hip=T(q.uniform(-.03,.03),-.10,4.10+q.uniform(-.03,.03)),wp='none',ph=i*1.1),-34)
# 飛んでいく盾だけの絵
for i in range(8):
    a=math.radians(360*i/8);c,s_=math.cos(a/2),math.sin(a/2);FN_=f'o{i+60}';add(FN_,dict(IC,wp='sword',two=1.,ss=0.),-60,dict(d=17,z=5,h=9,t=5,x=0.));_t=math.radians(24);ct,st_=math.cos(_t/2),math.sin(_t/2);FIG[FN_]['gr']=[-.55,2.55,0,st_*c,st_*s_,ct*s_,ct*c];FIG[FN_]['only']=1
for n in FIG:       # マシンガンのときの立ち・よろけ・回避も、ライフルではなくマシンガンを持つ
    if n in('mtalk','mev','maim','mrec','mfront') or n[:2]=='my':FIG[n]['p']=dict(FIG[n]['p'],wp='mg')
# ---- 防御：盾を体の前へ立て、腰を落として受ける（gd0 上げる途中・gd1 受ける形・gd2 当たった瞬間） ----
_g1=dict(IC,**dict(EM,hR=T(2.45,.75,.35)),**dict(ST,hip=T(0,.10,4.75),hr=T(5,0,-4),fR=T(1.55,1.35,0,4,0),fL=T(-1.6,-1.6,0,38,18)),tr=T(9,0,-10),hd=T(-12,0,6),hL=T(1.05,2.20,1.75),eL=T(1,-.35,-.5),sn=T(-.12,1,.06),ws=.5)
_g2=dict(_g1,hip=T(0,-.40,4.60),hr=T(-1,0,-4),tr=T(1,0,-12),hd=T(-5,0,6),hL=T(1.10,1.80,1.85),ws=1.4,ph=1.)
add('gd0',dict(_g1,hip=T(0,.05,5.1),tr=T(5,0,-8),hL=T(1.75,1.7,.7),sn=T(-.5,1,.05)),-34);add('gd1',_g1,-34);add('gd2',_g2,-34)
