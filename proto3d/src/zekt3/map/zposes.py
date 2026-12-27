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

for n in ['idle','ev','talkg','aim','rec']+[f'y{i:02d}' for i in range(12)]:
    f=FIG[n];c=dict(f['cam'])
    for k in('x','roll'):
        if k in c:c[k]=-c[k]
    if 'muz' in c:c['muz']=(c['muz'][0],-c['muz'][1],c['muz'][2]);c['look']=(-c['look'][0],*c['look'][1:])
    FIG['L'+n]=dict(f,yaw=-f['yaw'],cam=c)
