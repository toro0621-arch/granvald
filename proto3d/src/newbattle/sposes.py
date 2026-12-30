# ゼクト・シュッツェ（ニーナ）：静かな狙撃手。右利き。背中の狙撃銃と右腰の拳銃。ポーズは「右向き」で書き、最後に左右反対がわから撮る（味方なので左向き）
def an(K_,f):
    j=max(0,min(len(K_)-2,sum(x[0]<=f for x in K_)-1));(f0,a,_),(f1,b,e)=K_[j],K_[j+1];q=max(0,min(1,(f-f0)/(f1-f0)));q={'o':1-(1-q)**2.4,'i':q**2.2,'s':q*q*(3-2*q),'l':q}[e];return mix(a,b,q)
try:FX=json.load(open('/home/claude/z/ub/sfix.json')) if not os.environ.get('NOFIX') else {}
except Exception:FX={}
KY={}
def fx(n,d):d=dict(d,**{k:(tuple(v) if isinstance(v,list) else v) for k,v in FX.get(n,{}).items()});KY[n]=d;return d
KS_=dict(d=26,z=2.6,h=15.5,shift=4.0)
HG=dict(hR=T(2.35,.15,-1.15),eR=T(.7,-1,-.2),hL=T(2.35,.25,-1.10),eL=T(.7,-1,-.2))      # 腕を下げて立つ
I=dict(IDLE_Z,wp='none',gk=0.,rk=0.,lk=0.,pi=0.,cl=0.,cp=5.,hip=T(0,0,5.35),hr=T(1,0,4),tr=T(2,0,6),hd=T(-4,0,-4),fR=T(1.35,-.55,0,24,0),fL=T(-1.35,.65,0,14,0),wR=T(0,1,0),uR=T(0,0,1),pR=T(1.6,2.4,1.9),gg=T(1.2,1.2,1.6),gd=T(0,1,0),gu=T(0,0,1),gc=T(2.4,.1,1.8),ogx=1060.,ogt=0.,**HG)
add('idle',I,34,KS_)
add('ev',dict(I,hip=T(0,-.6,4.75),hr=T(-8,10,-8),tr=T(-7,8,2),hd=T(3,0,2),fR=T(1.5,.6,.15,10,-10),fL=T(-1.6,-1.9,.5,20,30),hR=T(2.7,.6,-.3),hL=T(2.7,.5,-.2),cp=16.,cl=14.),38,KS_)
GU=[.0,.75,1,.8,.35,.1,0,0,0,0,0,0]
for i,t in enumerate(YT):
    q=dict(stag(t,I)[0]);g=GU[i];q.update(hR=T(2.35+.2*g,.15+1.0*g,-1.15+1.9*g),eR=T(.8,-1,-.3),hL=T(2.35-.5*g,.25+1.5*g,-1.10+2.6*g),eL=T(1,-.4,-.6),cp=5.+12*g,cl=9.*g)
    for k,v in I.items():q.setdefault(k,v)
    add(f'y{i:02d}',q,38,KS_)
# ---- 狙撃銃の構え：左足を前に、体を右へ開いて、肩に当てる。目は照準器の高さ ----
GC_=dict(d=17,z=4.4,h=16.0,t=6.0,x=1.9)
A_=fx('aim',dict(I,gk=1.,rk=1.,lk=1.,hip=T(0,-.05,5.15),hr=T(2,0,-22),tr=T(3,0,-20),hd=T(6,0,36),fR=T(1.45,-1.5,0,46,0),fL=T(-1.30,1.55,0,2,0),gg=T(1.0,.9,1.55),eR=T(1,-.5,-.8),eL=T(.3,-.1,-1),ogx=1000.,ogt=10.,cp=8.))
RE=dict(A_,hip=T(0,-.28,5.08),tr=T(A_['tr'][0]-5,A_['tr'][1],A_['tr'][2]-6),gg=T(A_['gg'][0]+.04,A_['gg'][1]-.36,A_['gg'][2]+.12),gd=T(-.02,1,.10),cp=22.,cl=10.);lv=lambda n,d:dict(d,**{k:tuple(v) for k,v in FX.get(n,{}).items()})
add('aim',A_,56,GC_);add('rec',lv('rec_',RE),56,GC_);add('rec2',mix(A_,lv('rec_',RE),.45),56,GC_)
add('front',A_,18,dict(muz=(2.3,-1.05,-.25),lens=36,look=(.10,.62,-.02)))
add('talkg',I,34,KS_)
# 背中へ手をのばす → つかむ → 前へ回す → 左手をそえて肩へ
R1=dict(I,hip=T(0,0,5.25),tr=T(-1,0,-14),hd=T(-3,0,14),hR=T(2.75,-.55,.55),eR=T(1,-.7,-.2),rk=0.);R2=dict(R1,rk=1.);R3=mix(R2,A_,.5);R3.update(gk=.5,rk=1.,lk=0.,hL=T(2.0,1.6,-.1),eL=T(.8,-.5,-.8),cp=14.)
RK=[(0,I,'s'),(5,R1,'s'),(7,R2,'l'),(12,R3,'s'),(18,A_,'s'),(19.5,dict(A_,hip=T(0,-.05,5.09)),'o'),(21,A_,'s')]
for f in range(22):add(f'r{f:02d}',an(RK,f),56,GC_)
# ---- 必殺技のとき：もう一段しぼりこむ寄り。撃ったあと、銃をゆっくり下ろして背を向ける ----
SC=dict(d=9.5,z=6.0,h=8.6,t=8.1,x=.9,roll=-3)
add('sa',lv('sa_',A_),40,SC);add('sr',lv('sr_',RE),40,SC)
# ボルトを引いて、次の弾をこめる（前ななめ上から寄る）
A_.setdefault('bt',0.);A_.setdefault('bp',0.);B0_=dict(A_,cl=2.,hd=T(A_['hd'][0]+3,A_['hd'][1],A_['hd'][2]-4));B1_=dict(B0_,bt=1.);B2_=dict(B1_,bp=1.,tr=T(A_['tr'][0]-2,A_['tr'][1],A_['tr'][2]-5));BLC=dict(d=8.5,z=9.6,h=5.6,t=7.9,x=-.7,roll=4)
BLK=[(0,B0_,'s'),(4,B1_,'s'),(5,B1_,'s'),(8,B2_,'o'),(10,B2_,'s'),(13,B1_,'i'),(14,B1_,'s'),(18,B0_,'s')]
for f in range(18):add(f'l{f:02d}',an(BLK,f),-32,BLC)
ZC=dict(d=14,z=2.0,h=15.4,t=5.6,x=.4,roll=-2)
Z1=fx('low',dict(A_,hip=T(0,0,5.25),hr=T(1,0,-10),tr=T(1,0,-8),hd=T(2,0,4),gg=T(1.35,1.05,.35),gd=T(-.30,.80,-.62),eR=T(.8,-1,-.3),eL=T(.8,-.4,-1),ogx=960.))
for f in range(7):add(f'z{f}',an([(0,A_,'s'),(6,Z1,'s')],f),56,ZC)
add('win',dict(Z1,hip=T(0,0,5.4),hd=T(-2,0,-2)),20,dict(d=11,z=3.0,h=17.0,t=7.0,x=.6,roll=-3))
# ---- 拳銃：右腰から抜いて、半身で片手撃ち ----
PC=dict(d=13.5,z=3.4,h=14.6,t=6.0,x=1.0)
P0_=dict(I,pi=.25,tr=T(4,0,-4),hd=T(-4,0,6));PA=fx('pist',dict(I,pi=1.,hip=T(0,.05,5.1),hr=T(3,0,18),tr=T(2,0,20),hd=T(-4,0,-32),fR=T(1.35,1.5,0,2,0),fL=T(-1.45,-1.5,0,44,0),pR=T(1.35,3.05,2.05),wR=T(0,1,.02),uR=T(0,0,1),eR=T(1,-.2,-.9),hL=T(2.5,-.3,-.7),eL=T(1,-1,-.2)))
PR_=dict(PA,pR=T(PA['pR'][0]+.03,PA['pR'][1]-.42,PA['pR'][2]+.38),wR=T(0,1,.30),tr=T(0,0,17),cp=12.);PR_=lv('pr_',PR_)
PK=[(0,dict(I,pi=.02,hR=T(2.4,.0,-1.1)),'l'),(.99,dict(I,pi=.02),'l'),(1,dict(I,pi=.05),'l'),(3,P0_,'s'),(9,PA,'s'),(10.5,dict(PA,hip=T(0,.05,5.04)),'o'),(12,PA,'s')]
for f in range(1,13):add(f'p{f:02d}',an(PK,f),48,PC)
add('pa',PA,48,PC);add('pr',PR_,48,PC);add('ps',mix(PA,PR_,.4),48,PC)
add('pf',PA,20,dict(muz=(1.6,-.75,-.20),lens=24,look=(.02,.42,-.02)))
# ---- 防御：腕を前で交差し、腰を落として受ける ----
G1=dict(I,hip=T(0,-.15,4.75),hr=T(6,0,2),tr=T(12,0,4),hd=T(-14,0,-4),fR=T(1.6,-1.4,0,34,8),fL=T(-1.5,1.3,0,6,0),hR=T(.62,2.05,2.75),eR=T(1,-.1,-.9),hL=T(.30,2.45,2.45),eL=T(1,-.1,-.9),cp=10.,cl=8.)
G2=dict(G1,hip=T(0,-.65,4.55),hr=T(-2,0,2),tr=T(2,0,4),hd=T(-6,0,-4),hR=T(.70,1.65,2.75),hL=T(.4,2.0,2.45),cp=24.,cl=20.)
for i,q in enumerate((mix(I,G1,.55),G1,G2)):add(f'gd{i}',q,38,KS_)
for n,f in FIG.items():
    c=dict(f['cam'])
    for k in('x','roll'):
        if k in c:c[k]=-c[k]
    if 'muz' in c:c['muz']=(c['muz'][0],-c['muz'][1],c['muz'][2]);c['look']=(-c['look'][0],*c['look'][1:])
    f['yaw']=-f['yaw'];f['cam']=c
