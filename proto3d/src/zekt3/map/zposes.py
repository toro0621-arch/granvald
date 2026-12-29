_b=open('/home/claude/proto/bfig.py').read();_a=open('/home/claude/proto/anim.py').read();_m=open('/home/claude/proto/mech.py').read()
exec(_m[_m.index('IDLE_C=dict('):_m.index('\n\n# =',_m.index('IDLE_Z=dict('))]);exec(_a[_a.index('def K('):_a.index('# 普段の立ち姿')]);exec(_a[_a.index('STAND_C=K('):_a.index('def make(I')])
IC=dict(STAND_C,kn=.10);IZ=dict(STAND_Z,kn=.10);MG=None;who='zekt'
exec(_b[_b.index('SIDE=dict('):_b.index("if who=='cal':")])
_z=_b[_b.index("\nelse:\n    ax=dict(IZ,wp='axe')")+7:_b.index("if MG and who=='cal':")];import textwrap;exec(textwrap.dedent(_z))
def UP(n,**k):FIG[n]=dict(FIG[n],p=dict(FIG[n]['p'],**k))
FL=dict(hL=T(2.35,.55,-.75),eL=T(.8,-1,-.1))
for n in list(FIG):
    p=dict(FIG[n]['p']);s=p['hr'][0]+p['tr'][0]
    if s<0:p['hr']=(p['hr'][0]*.55,*p['hr'][1:]);p['tr']=(p['tr'][0]*.55,*p['tr'][1:])
    p['hd']=(max(-16,min(12,p['hd'][0])),*p['hd'][1:]);p['wp']='rifle';p.pop('axm',None);FIG[n]['p']=p
# ライフル：左手をそえる
UP('idle',**FL);UP('talkg',hR=T(1.55,1.15,.35),wR=T(-.55,1,-.22),sup=1.36,eL=T(1,-.3,-.8))
# 構え：右手で引き金を握って、銃を前へ突き出す。ひじは下。左手は前のほうを支えるだけ
UP('aim',sup=1.05,tr=T(9,0,20),hR=T(1.35,2.45,1.75),eR=T(.75,-.25,-1),wR=T(-.10,1,.06),eL=T(.8,-.1,-1))
UP('rec',sup=1.05,tr=T(3,0,16),hR=T(1.40,2.05,1.95),eR=T(.8,-.3,-1),wR=T(-.08,1,.10),eL=T(.8,-.1,-1))
UP('front',sup=1.05,tr=T(8,0,20),hR=T(1.25,2.45,1.85),eR=T(.8,-.2,-1),wR=T(-.18,1,0),eL=T(.9,-.2,-1))
UP('talkg',hR=T(1.75,1.55,.55),eR=T(1,-.7,-.3),wR=T(-.35,1,-.12),sup=1.10,eL=T(1,-.3,-.8))
UP('ev',hL=T(2.6,.4,1.2),eL=T(1,-.8,0))
# よろけ：とっさに左腕で頭と胸をかばい、はじかれる
GU=[.0,.75,1,.8,.35,.1,0,0,0,0,0,0]
for i in range(12):
    p=FIG[f'y{i:02d}']['p'];g=GU[i];a,b=p['hL'],T(.55,2.35,1.75);h=T(*[x+(y-x)*g for x,y in zip(a,b)]) if i else T(2.35,.6,-.5);UP(f'y{i:02d}',hL=h if i<5 else T(2.4,.55,-.5+.6*max(0,(8-i)/4)),eL=T(1,-.5+.3*g,-.4*g))
UP('dash',wp='rifle',hR=T(2.35,.9,.45),eR=T(.6,-1,0),wR=T(.10,1,-.55),uR=T(0,.4,1),hL=T(2.3,1.7,1.0),eL=T(.7,-.6,-.8))
# 斧：背中の左から抜いて、両手で上段から振り下ろす
A2=dict(wp='axe',axm='two',eR=T(1,-.25,-.55),eL=T(1,-.35,-.55))
D0=dict(IZ,wp='rifle',hip=T(0,.1,4.75),hr=T(4,0,4),tr=T(5,0,-6),hd=T(-6,0,4),fR=T(1.6,1.2,0,14,0),fL=T(-1.6,-1.3,0,30,0),hR=T(2.3,1.1,.1),eR=T(.8,-1,0),wR=T(.05,1,-.6),uR=T(0,.5,1),eL=T(1,-.1,.9))
DZ=dict(d=8.6,z=5.0,h=12.0,t=8.1,x=.2,roll=-5)
add('x0',dict(D0,axm='back',grab=1,gl=4.55),18,DZ);add('x1',dict(D0,axm='left',gl=4.3,tr=T(3,4,-2),hL=T(1.95,-.15,3.75),aD=T(.10,-.22,1),aE=T(-.2,1,.2)),18,DZ)
add('x2',dict(D0,**dict(A2,eR=T(1,-.2,-.2)),gl=2.7,gr=4.1,tr=T(4,0,4),hR=T(.55,1.35,3.9),wR=T(.62,-.30,1),uR=T(.7,.6,-.2)),18,DZ);add('x3',dict(D0,**A2,tr=T(6,0,-2),hR=T(1.25,1.25,3.65),wR=T(.90,.0,.55),uR=T(.2,1,-.3)),18,DZ)
LZ=dict(kn=.12,fR=T(1.25,2.3,0,8,0),fL=T(-1.55,-2.3,.14,34,26))
def X2(hz,h,t,hd,hand,sh,ed):return dict(IZ,**A2,**LZ,hip=T(0,.35,hz),hr=T(*h),tr=T(*t),hd=T(*hd),hR=T(*hand),wR=T(*sh),uR=T(*ed))
ch=[X2(4.75,(-2,0,-10),(-7,4,-20),(4,0,26),(1.05,.15,3.75),(.35,-.95,.45),(.15,.4,1)),X2(4.70,(2,0,-6),(-2,2,-12),(-2,0,14),(.75,1.15,4.05),(.18,-.42,1),(.1,1,.4)),X2(4.45,(8,0,2),(7,0,-2),(-10,0,2),(.55,2.35,3.4),(.05,.35,1),(0,1,-.35)),
    X2(4.20,(13,0,8),(14,0,8),(-16,0,-10),(.45,2.75,2.25),(.0,.95,.42),(0,.4,-1)),X2(4.02,(16,0,12),(20,-3,14),(-22,0,-18),(.40,2.55,1.25),(-.03,1,-.12),(0,-.1,-1)),X2(3.92,(17,0,15),(25,-4,18),(-26,0,-24),(.35,2.35,.65),(-.06,.95,-.38),(0,-.4,-1))]
chop=lambda t:(lambda i:mix2(ch[i],ch[i+1],t-i))(min(4,int(t)))
def mix2(a,b,t):return {k:(tuple(p+(q-p)*t for p,q in zip(a[k],b[k])) if isinstance(b[k],tuple) else b[k] if isinstance(b[k],str) else a[k]+(b[k]-a[k])*t) for k in b if k in a}
FZ=dict(d=11.5,z=2.2,h=18.5,t=6.3,x=2.6,roll=7)
for i,t in enumerate((.6,1.2,1.8,2.4,3.0,3.6,4.2,5.0)):add(f'f{i}',chop(t),58,FZ,1.)
WZ=dict(d=7.8,z=4.6,h=12.4,t=9.0,x=.3,roll=8)
w0=X2(4.7,(5,0,4),(6,0,6),(-9,0,-6),(1.35,1.15,3.75),(.88,-.02,.52),(.1,1,-.3));w1=X2(4.85,(2,0,-4),(1,0,-6),(-4,0,10),(1.45,.55,4.35),(.97,-.28,.20),(.2,.7,.7))
for i,t in enumerate((0,.4,.75,1.)):add(f'w{i}',mix2(w0,w1,t),16,WZ,1.)
add('w4',dict(w1,tr=T(-1,0,-8),hR=T(1.45,.40,4.42)),16,WZ,1.)
# 斧を持ったあとの立ち・回避・よろけ：体の前で斜めに構える
AI=dict(A2,hR=T(1.75,1.45,1.15),wR=T(.62,.55,.62),uR=T(.5,.5,-.8))
add('aidle',dict(FIG['idle']['p'],**AI,tr=T(3,0,-6)),52);add('aev',dict(FIG['ev']['p'],**AI),46)
for i in range(12):
    p=FIG[f'y{i:02d}']['p'];g=max(GU[i],0);add(f'ay{i:02d}',dict(p,**dict(AI,hR=T(1.75-.45*g,1.45+.35*g,1.15+1.1*g),wR=T(.62+.3*g,.55-.35*g,.62))),52)
# 締め：設定画の立ち姿（左手で斧を立てる）で銃を肩へ／銃を構えて顔を上げる
def VW(h,z,cz,d,x):return dict(eyeto=((x*.4,-d,cz),(x,0,z)),vh=h/d)
for i in range(5):
    t=i/4;t=1-(1-t)**2;add(f'za{i}',dict(IZ,rest=1,axm='rest',wp='rifle',hr=T(0,0,0),tr=T(0,0,0),hd=T(12-16*t,0,4),hR=T(2.35-.35*t,.75+.55*t,-.35+1.35*t),eR=T(.8,-1,-.2),wR=T(.05+.10*t,.75-.35*t,-.7+1.7*t),uR=T(0,.6+.2*t,.8-1.0*t)),20,VW(7.8,7.5,6.4,13,.25))
    add(f'zr{i}',dict(FIG['talkg']['p'],tr=T(8-5*t,0,-12+4*t),hd=T(12-15*t,0,8-4*t),hR=T(1.45,1.05+.15*t,.25+.75*t),wR=T(-.55,1,-.45+.45*t)),20,VW(6.1,8.6,7.8,13,-.2))
FIG['front']['cam']=dict(muz=(1.7,-.55,-.45),lens=22,look=(.05,.42,-.05))

# ---- ブルーノの必殺技「ドタマかち割り」（B で始まる名前。右向きで書いて、最後に左向きに撮る） ----
_air=lambda **k:dict(IZ,**{**A2,'kn':.12,**k})
SH_=dict(d=8.2,z=5.6,h=9.6,t=8.6,x=.1,roll=-4)      # 肩にかついだ上半身
FR=dict(free=1,gr=2.9)
s0=dict(X2(5.0,(0,0,4),(3,0,6),(-6,0,-6),(1.55,1.30,1.45),(.34,-.70,.66),(.2,.7,.6)),**FR,hL=T(2.45,.7,.2),);s0['eL']=T(1,-.7,-.1);s1=dict(s0,hip=T(0,-.1,4.75),tr=T(9,-3,14),hd=T(-14,0,-14),hR=T(1.50,1.35,1.42),wR=T(.40,-.78,.55),hL=T(2.2,1.35,.75))
for i,t in enumerate((0,.35,.75,1.)):add(f'Ba{i}',mix2(s0,s1,t),30,SH_,1.)
GC=dict(d=14,z=2.0,h=15.8,t=5.3,x=1.0,roll=-2)      # 斧を後ろへ引いて、地面すれすれを突っこむ
d0=_air(hip=T(0,.5,4.55),hr=T(26,0,4),tr=T(16,0,-10),hd=T(-36,0,8),hR=T(2.35,-.75,.55),eR=T(1,-.6,.2),free=1,gr=2.0,hL=T(2.0,1.9,.9),eL=T(1,-.3,-.8),wR=T(.35,-.86,.42),uR=T(.1,-.4,-1),fL=T(-1.25,-4.3,1.1,10,60),fR=T(1.3,.9,1.0,6,24))
for i in range(4):q=(0,.5,1,.5)[i];add(f'Bd{i}',dict(d0,hip=T(0,.5,4.55+.06*q),fL=T(-1.25,-4.3+.1*q,1.1,10,60+3*q)),60,GC,1.)
KC=dict(d=13,z=2.2,h=17.6,t=6.4,x=1.7,roll=2)      # 踏みこむ → 上段 → 頭に当たる → 食いこむ → 断ち切る → 斧を肩へ戻す（ぜんぶ同じカメラ）
LG_=dict(fR=T(1.35,2.6,0,8,0),fL=T(-1.6,-2.4,.14,34,28));ST_=dict(fR=T(1.45,.9,.55,8,10),fL=T(-1.6,-1.9,.05,34,20))
k0=X2(4.7,(10,0,2),(8,0,-8),(-16,0,6),(2.30,-.10,2.0),(.28,-.80,.60),(.1,.7,.6));k0.update(ST_,free=1,gr=2.4,hL=T(2.1,1.6,1.2),eL=T(1,-.3,-.7))
k1=X2(5.0,(2,0,-4),(-4,0,-12),(-4,0,14),(.95,.75,4.30),(.15,-.55,1),(.1,1,.45));k1.update(ST_,gr=2.9,gl=1.5)
k2=dict(k1,hip=T(0,-.1,5.05),hr=T(0,0,-6),tr=T(-9,0,-16),hR=T(.95,.55,4.35),wR=T(.14,-.80,.85),uR=T(.1,.85,.8),fR=T(1.45,1.5,1.0,8,16))
k3=X2(4.55,(9,0,2),(5,0,-2),(-14,0,4),(.62,2.0,3.75),(.08,.35,1),(0,1,-.35));k3.update(LG_,gr=2.9,gl=1.5)
k4=X2(4.35,(13,0,6),(11,0,4),(-18,0,-4),(.55,2.55,2.95),(.08,.94,.36),(0,.36,-1));k4.update(LG_,gr=2.9,gl=1.5)      # 当たる瞬間
k5=X2(4.10,(15,0,8),(15,0,6),(-20,0,-8),(.55,2.60,2.25),(.10,.97,.16),(0,.16,-1));k5.update(LG_,gr=2.9,gl=1.5)      # 体重をかけて、胸まで食いこませる
k6=X2(3.80,(18,0,10),(24,-3,8),(-25,0,-12),(.55,2.55,1.55),(.14,.96,.03),(0,.03,-1));k6.update(LG_,gr=2.9,gl=1.5)      # 断ち切って、下まで振り抜く
k7=dict(k6,hip=T(0,.35,3.72),tr=T(27,-4,8),hR=T(.55,2.50,1.40),wR=T(.15,.96,-.02),uR=T(0,-.02,-1))
k8=dict(s0,**ST_);k8.update(hip=T(0,.2,4.85),hr=T(3,0,2),tr=T(4,0,4),hd=T(-9,0,-4),fR=T(1.45,1.9,0,8,0),fL=T(-1.6,-1.7,0,34,14),hR=T(1.62,1.40,1.62),wR=T(.46,-.40,1))
k75=dict(mix2(k7,k8,.5),hR=T(1.6,1.6,2.6),wR=T(.30,.10,1),uR=T(0,1,-.1),free=1,gr=2.7,hL=T(2.3,1.2,.6))
BK=[k0,mix2(k0,dict(k1,free=0),.35),mix2(k1,k2,0),mix2(k1,k2,.5),k2,mix2(k2,k3,.55),k3,mix2(k3,k4,.6),k4,mix2(k4,k5,.5),k5,mix2(k5,k6,.5),k6,k7,mix2(k7,k75,.6) if 0 else k75,mix2(k75,k8,.6),k8]
for i,p_ in enumerate(BK):add(f'Bk{i:02d}',p_,64,KC,1.)
# ---- コンボ（2026-12-28）：撃ちながら突っこむ（Br）→ 袈裟斬り → 下から斬り上げて浮かせる → そのまま上段（Bs）→ Bk04〜の振り下ろしへ ----
RC=dict(d=14,z=2.0,h=15.8,t=5.6,x=.9,roll=3)
rg=dict(FIG['aim']['p'],hip=T(0,.6,4.45),hr=T(20,0,0),tr=T(10,0,20),hd=T(-28,0,-6),fL=T(-1.25,-4.1,1.0,10,58),fR=T(1.3,1.1,.8,6,20),kn=.12)
for i in range(4):
    k=(1,.3,.8,0)[i];add(f'Br{i}',dict(rg,hip=T(0,.6-.10*k,4.45+.05*(i%2)),tr=T(10-3*k,0,20-2*k),hR=T(1.35,2.45-.35*k,1.85),wR=T(-.10,1,.25),fL=T(-1.25,-4.1+.12*i,1.0,10,58+2*i)),60,RC,1.)
TW=dict(gr=2.9,gl=1.5)
a0=X2(4.85,(6,0,-6),(2,0,-16),(-10,0,14),(1.75,.45,3.95),(.55,-.45,.95),(-.5,.6,.55));a0.update(ST_,**TW)
a1=X2(4.40,(12,0,2),(9,0,2),(-17,0,0),(.95,2.35,3.05),(.20,.95,.40),(-.55,.30,-.80));a1.update(LG_,**TW)
a2=X2(4.15,(15,0,8),(15,0,14),(-20,0,-14),(.10,2.45,1.75),(-.30,.90,-.10),(-.65,-.30,-.70));a2.update(LG_,**TW)
a3=X2(3.95,(17,0,12),(18,0,22),(-22,0,-22),(-.30,1.85,1.10),(-.75,.45,-.42),(-.45,-.20,.85));a3.update(LG_,**TW)
b0=dict(a3,wR=T(-.45,.80,-.55),uR=T(-.10,.45,.85),hR=T(.05,2.15,.95))
b1=X2(4.35,(12,0,4),(8,0,4),(-16,0,-6),(.50,2.65,2.10),(.02,1,-.02),(.05,.05,1));b1.update(LG_,**TW)
b2=X2(4.95,(2,0,0),(-4,0,-4),(-8,0,6),(.62,2.05,3.75),(.06,.50,.95),(.10,-.90,.45));b2.update(LG_,**TW);b2.update(fL=T(-1.6,-2.2,.20,34,34))
b3=X2(5.10,(-2,0,-5),(-9,0,-12),(0,0,14),(.80,1.05,4.35),(.10,-.25,1),(.95,.15,.1));b3.update(LG_,**TW);b3.update(fL=T(-1.6,-2.0,.12,34,28))
BS=[a0,mix2(a0,a1,.5),mix2(a0,a1,.82),a1,mix2(a1,a2,.6),a2,mix2(a2,a3,.55),b0,mix2(b0,b1,.55),b1,mix2(b1,b2,.5),b2,mix2(b2,b3,.6),b3]
for i,p_ in enumerate(BS):add(f'Bs{i:02d}',p_,64,KC,1.)
# ---- オットーの必殺技（j＝跳びさがりながら連射、n＝着地して滑る、h＝踏んばって重い一発、c＝寄り）。銃は右手、左手をそえる ----
GR_=dict(FIG['aim']['p'],kn=.12);JB=dict(d=14,z=6.4,h=18.5,t=7.4,x=.6)
gj=dict(GR_,hip=T(0,-.2,7.1),hr=T(-6,0,0),tr=T(6,0,20),hd=T(-4,0,-8),fR=T(1.35,1.5,2.7,8,-8),fL=T(-1.35,-.9,2.5,14,44),hR=T(1.35,2.45,1.85),wR=T(-.10,1,.02),ws=1.)
for i in range(4):
    k=(1,.3,.85,0)[i];add(f'Bj{i}',dict(gj,hip=T(0,-.2-.12*k,7.1),tr=T(6-3.5*k,0,20-2*k),hR=T(1.35,2.45-.35*k,1.88),fR=T(1.35,1.5+.1*i,2.7,8,-8-3*i)),60,JB,1.)
HB_=dict(d=14,z=4.6,h=16.2,t=5.9,x=1.2);WL=dict(fR=T(1.5,-1.9,.0,34,4),fL=T(-1.45,2.1,0,8,0))
gn=dict(GR_,**WL);gn.update(hip=T(0,-.1,4.25),hr=T(10,0,0),tr=T(10,0,18),hd=T(-18,0,-6),hR=T(1.35,2.3,1.6),wR=T(-.10,1,.20))
gh=dict(gn,hip=T(0,.1,4.72),hr=T(5,0,0),tr=T(6,0,20),hd=T(-9,0,-8),hR=T(1.35,2.45,1.85),wR=T(-.10,1,.10))
add('Bn0',gn,62,HB_,1.);add('Bn1',mix2(gn,gh,.6),62,HB_,1.);add('Bh0',gh,62,HB_,1.)
add('Bh1',dict(gh,hip=T(0,-.42,4.55),hr=T(-3,0,0),tr=T(-5,0,14),hd=T(3,0,-6),hR=T(1.40,1.95,2.0),wR=T(-.08,1,.34)),62,HB_,1.);add('Bh2',dict(gh,hip=T(0,-.22,4.62),hr=T(1,0,0),tr=T(0,0,17),hd=T(-3,0,-7),hR=T(1.38,2.2,1.92),wR=T(-.09,1,.20)),62,HB_,1.)
# 正面：画面に向かって撃つ（v＝ブルーノ・突っこみながら／w＝オットー・踏んばって）
for i in range(2):
    add(f'Bv{i}',dict(FIG[f'Br{i}']['p'],hr=T(12,0,0),tr=T(9-2*(1-i),0,14),hd=T(-20,0,-10)),10,dict(muz=(1.9,-.5,-.9),lens=20,look=(.05,.40,-.05)),1.);add(f'Bw{i}',dict(gh if i else FIG['Bh2']['p']),12,dict(muz=(1.8,-.5,-.6),lens=20,look=(.05,.42,-.05)),1.)
add('Bc0',dict(gh,tr=T(8,0,24),hd=T(-10,0,-14)),66,dict(d=9.4,z=7.4,h=8.2,t=8.0,x=1.2),1.)
import json as _js,os as _os
# ライフルの両手の構え（左手は開いて、弾倉の前を下から支える）は zsup.py で探した値（zsup.json）で上書きする
if _os.path.exists('/home/claude/z/zm/zsup.json') and not _os.environ.get('NOSUP'):
    for n,v in _js.load(open('/home/claude/z/zm/zsup.json')).items():FIG[n]['p'].pop('sup',None);FIG[n]['p'].update({k:(tuple(x) if isinstance(x,list) else x) for k,x in v.items()})
# 撃つポーズの銃口は、画面の上で水平にそろえる（zlevel.py で探した値。下や上を向いて撃っているように見えないように）
if _os.path.exists('/home/claude/z/zm/glev.json') and not _os.environ.get('NOLEV'):
    for n,v in _js.load(open('/home/claude/z/zm/glev.json')).items():FIG[n]['p']['wR']=(*FIG[n]['p']['wR'][:2],v)
# 斧の持ち方：柄が体に入らない・手首が自然になる所を zfix.py で探した値（bfix.json）で上書きする
_j,_o=_js,_os
if _o.path.exists('/home/claude/z/zm/bfix.json') and not _o.environ.get('NOFIX'):
    for n,v in _j.load(open('/home/claude/z/zm/bfix.json')).items():FIG[n]['p'].update({k:(tuple(x) if isinstance(x,list) else x) for k,x in v.items()})
for n in[n for n in FIG if n[0]=='B']:
    f=FIG[n];c=dict(f['cam']);[c.__setitem__(k,-c[k]) for k in('x','roll') if k in c];FIG[n]=dict(f,yaw=-f['yaw'],cam=c)
# 味方の斧も右手のまま左向きに撮る
# ---- 防御：左腕を顔と胸の前に立て、腰を落として踏んばる ----
_g1=dict(FIG['idle']['p'],hip=T(0,.05,4.72),hr=T(6,0,4),tr=T(12,0,-10),hd=T(-14,0,6),fR=T(1.6,1.4,0,4,0),fL=T(-1.55,-1.7,0,34,18),hL=T(.55,2.45,2.35),eL=T(1,-.15,-.8),hR=T(2.05,1.15,.35),eR=T(.9,-1,-.2),wR=T(-.35,1,.35),uR=T(0,-.3,1))
_g2=dict(_g1,hip=T(0,-.50,4.55),hr=T(-1,0,4),tr=T(3,0,-12),hd=T(-6,0,6),hL=T(.65,2.05,2.45))
add('gd0',mix2(dict(FIG['idle']['p']),_g1,.55),FIG['idle']['yaw']);add('gd1',_g1,FIG['idle']['yaw']);add('gd2',_g2,FIG['idle']['yaw'])

for n in ['idle','ev','talkg','aim','rec','gd0','gd1','gd2']+[f'y{i:02d}' for i in range(12)]+['dash','aidle','aev']+[f'ay{i:02d}' for i in range(12)]+[f'x{i}' for i in range(4)]+[f'w{i}' for i in range(5)]+[f'f{i}' for i in range(8)]:
    f=FIG[n];c=dict(f['cam'])
    for k in('x','roll'):
        if k in c:c[k]=-c[k]
    if 'muz' in c:c['muz']=(c['muz'][0],-c['muz'][1],c['muz'][2]);c['look']=(-c['look'][0],*c['look'][1:])
    FIG['L'+n]=dict(f,yaw=-f['yaw'],cam=c)
exec(open('/home/claude/z/zm/tzoom.py').read()) if _os.environ.get('TZOOM') else None
