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
