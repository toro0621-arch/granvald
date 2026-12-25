"""fmap.py（段差のある第2話〜第8話）から、なだらかな1枚の地面にした fmap5.py を作る。
SOFT：岸を自然にする話（川・湖）。第8話の運河は石の岸なので、まっすぐ残す（HARD）"""
import re
s=open('/home/claude/proto/fmap.py').read(); s4=open('/home/claude/proto/e4.py').read()
def r(a,b,n=1):
    global s; assert a in s,a[:90]; s=s.replace(a,b,n)
def cut4(a,b): i=s4.index(a); return s4[i:s4.index(b,i)]
# 高さ
r("        hs[i,j]=hbase(i,j); ty[i,j]=typ(i,j)\n","        ty[i,j]=typ(i,j); hs[i,j]=hraw(i,j)\n")
r("hs={}; ty={}\n","""hs={}; ty={}; HARD=EP=='8'; WL=-.95 if HARD else -.62
def hraw(i,j):      # なめらかにする前の、マスの高さ
    x,y=i,NY-1-j; t=ty[i,j]; g=ground(x,y)
    if t in 'WR': return 0 if HARD else -1.45
    if t in 'QS': return 0 if HARD else -1.25
    return g+(2.3 if t=='M' and cragk(x,y)>0 else 0)
""")
r("""ch=dict(hs)      # 機体が立つ高さ（橋は水の上）
for c_,t_ in ty.items():
    if t_=='Q': ch[c_]=.35
""","")
lib=cut4("import numpy as np","def Hf(x,y):").replace("WL=-.62; ","")
r("inside=lambda c:0<=c[0]<NX and 0<=c[1]<NY\n",lib+"""def fld(f,sg):     # マスの印を、なめらかな 0〜1 の面にする
    a=np.zeros((NG,NG)); 
    for (i,j),t in ty.items(): a[i-I0,j-J0]=1. if f(i,j,t) else 0.
    a=_bl(np.repeat(np.repeat(a,QN,0),QN,1),QN*sg)
    def g(x,y):
        a_,b=cellof(x,y); p=int(max(0,min(NG*QN-1,(a_+.5-I0)*QN))); q=int(max(0,min(NG*QN-1,(b+.5-J0)*QN))); return float(a[p,q])
    return g
inside=lambda c:0<=c[0]<NX and 0<=c[1]<NY
flat_=fld(lambda i,j,t:t in 'CHDBEXGVNYQ' or (t in 'WR' and HARD) or (EP in '78' and inside((i,j))),1.0); wet_=fld(lambda i,j,t:t in 'WRS',.9); ford_=fld(lambda i,j,t:t=='S',.45)
def Hf(x,y):       # 地面の高さ。建物・壁のまわりは、傾かないように平らに寄せる
    n=1.35*noise.noise((x*.036,y*.036,17))+.42*noise.noise((x*.11,y*.11,23)); n=n if n>-.2 else -.2+(n+.2)*.35
    return float(Hs(x,y))+(n+.10*noise.noise((x*.35,y*.35,29)))*(1-min(1,flat_(x,y)*1.5))
for (i,j) in hs: hs[i,j]=Hf(*wpos(i,j))
ch=dict(hs)        # 機体が立つ高さ（橋は水の上、城壁は上）
for c_,t_ in ty.items():
    if t_=='Q': ch[c_]=.35
    if t_=='Y': ch[c_]=2.7
    if HARD and t_ in 'WR': ch[c_]=-.95
FLT='WRQ' if HARD else 'Y'       # ページで、平らなマスとして扱う種類
""")
r("def height(x,y): a,b=cellof(x,y); return hs.get((round(a),round(b)))","""def height(x,y):
    a,b=cellof(x,y); c=(round(a),round(b))
    if c not in hs or (HARD and ty[c] in 'WRQ'): return None
    h=Hf(x,y); return None if not HARD and h<WL+.12 and wet_(x,y)>.02 else h
FLD=list(globals().get('WO',[]))
"""+cut4("def field(x,y):","# 草地の材質に")+"""def road(x,y):     # 道と、土・石畳の広場：(土, 石畳)。ふちは広くぼかし、はしは丸く消える
    a,b=cellof(x,y); gy=NY-1-b; cl=lambda v:max(0,min(1,v)); m=g=0; wa=.22*noise.noise((x*.10,y*.10,3)); wb=.22*noise.noise((x*.10,y*.10,8)); w1=.060*noise.noise((x*.32,y*.32,5))+.030*noise.noise((x*1.0,y*1.0,15))
    for w,c,p in ROADS:
        d=rdist(a+(0 if c else wa),gy+(0 if c else wb),p)+w1; m=max(m,1-cl((d-w+.05)/.21))
        if c: g=max(g,1-cl((d-w+.08)/.17))
    n=.30*noise.noise((x*.28,y*.28,5))
    for x0,x1,y0,y1,c in YARDS:
        cx,cy_=(x0+x1)/2,(y0+y1)/2; hx,hy=(x1-x0+1)/2,(y1-y0+1)/2; q=min(hx,hy,1.4)*(.35 if c else .8); u,v=abs(a-cx)-hx+q,abs(gy-cy_)-hy+q; d=math.hypot(max(0,u),max(0,v))+min(0,max(u,v))-q+w1+(n if not c else n*.25); m=max(m,1-cl((d+.08)/.30))
        if c: g=max(g,1-cl((d+.10)/.17))
    return cl(m),cl(g)
""")
# 境目を、石ひとつ・土のつぶの大きさでまだらに混ぜる
r("cob=mixn(ed.outputs[0]",cut4("def fuz(","cob=mixn(")+"cob=mixn(ed.outputs[0]")
r("a1=mixn(sp.outputs[0],old,c1.outputs[0]); a2=mixn(sp.outputs[1],a1,cob)","a1=mixn(mR,old,c1.outputs[0]); a2=mixn(mG,a1,cob)")
r("L.new(sp.outputs[1],hm.inputs[1])","L.new(mG,hm.inputs[1])")
# 地面
i=s.index("# ---- 地面 ----"); j=s.index("# ---- 草の葉 ----")
g4=cut4("nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; o_=","gq=5 if")
s=s[:i]+"# ---- 地面 ----\n"+g4+"""gq=5 if smp<8 else 14; vi={}; vs=[]; fs=[]; cs=[]; sm_=lambda v,a,b:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
for (i,j) in hs:
    if HARD and ty[i,j] in 'WRQ': continue
    g=gq if inside((i,j)) or gq<6 or nearroad(i,NY-1-j) else 8
    for a in range(g):
        for b_ in range(g):
            q=[]
            for da,db in((0,0),(1,0),(1,1),(0,1)):
                u=i-.5+(a+da)/g; v=j-.5+(b_+db)/g; k=(round(u*280),round(v*280))
                if k not in vi:
                    px,py=wpos(u,v); h=Hf(px,py); r_,c_=road(px,py); r_=max(r_,(1-max(0,min(1,(field(px,py)+.16)/.34)))*.95)
                    mr_=0
                    for uu,vv in((.30,0),(-.30,0),(0,.30),(0,-.30),(0,0)): mr_+=(ty.get((round(u+uu),round(v+vv)))=='M')*.2
                    mr_=sm_(mr_+.45*noise.noise((px*.35,py*.35,3)),.45,.75); st_=math.hypot(Hf(px+.6,py)-h,Hf(px,py+.6)-h)/.6; mr_=max(mr_,sm_(st_+.12*noise.noise((px*.4,py*.4,31)),.50,.80)*(wet_(px,py)<.05)); r_*=1-mr_; c_*=1-mr_
                    sh_=0 if HARD else (1-sm_(h+.25*noise.noise((px*.5,py*.5,12)),WL+.05,WL+.62))*min(1,wet_(px,py)*4)
                    vi[k]=len(vs); vs.append((px,py,h-.05*r_+.05*noise.noise((px*.6,py*.6,7))*(1-min(1,flat_(px,py)*1.5))+mr_*.25*noise.noise((px*.7,py*.7,2)))); cs.append((max(r_,sh_),c_*(1-sh_),mr_,1))
                q.append(vi[k])
            fs.append(q)
o=mesh('land',vs,fs,GRASS,True); at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c]); print('地面',len(vs),flush=True); del vi,vs,fs,cs
WC_=[c for c,t in ty.items() if t in 'WRSQ']
if WC_ and not HARD:      # 水面。浅瀬は、水の色をじわっと川底の色に混ぜる
    nt=WATER.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; o_=b.inputs['Base Color'].links[0].from_socket; pn=N.new('ShaderNodeNewGeometry'); f1=N.new('ShaderNodeTexNoise'); f1.inputs['Scale'].default_value=1.1; f1.inputs['Detail'].default_value=8; L.new(pn.outputs['Position'],f1.inputs['Vector']); f2=N.new('ShaderNodeValToRGB'); f2.color_ramp.elements[0].position=.36; f2.color_ramp.elements[1].position=.64; f2.color_ramp.elements[0].color=(.10,.15,.13,1); f2.color_ramp.elements[1].color=(.34,.33,.25,1); L.new(f1.outputs[0],f2.inputs[0]); va=N.new('ShaderNodeVertexColor'); va.layer_name='c'; vs_=N.new('ShaderNodeSeparateColor'); L.new(va.outputs[0],vs_.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=.7; q.inputs[2].default_value=-.35; L.new(f1.outputs[0],q.inputs[0]); q2=N.new('ShaderNodeMath'); L.new(q.outputs[0],q2.inputs[0]); L.new(vs_.outputs[0],q2.inputs[1]); z=N.new('ShaderNodeMapRange'); z.interpolation_type='SMOOTHSTEP'; z.inputs[1].default_value=.18; z.inputs[2].default_value=.72; L.new(q2.outputs[0],z.inputs[0]); m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(z.outputs[0],m.inputs[0]); L.new(o_,m.inputs[6]); L.new(f2.outputs[0],m.inputs[7]); L.new(m.outputs[2],b.inputs['Base Color'])
    A_={(i+a,j+b_) for i,j in WC_ for a in(-2,-1,0,1,2) for b_ in(-2,-1,0,1,2)}; vs=[];fs=[];cs=[]; vi={}
    for (i,j) in A_:
        for a in range(4):
            for b_ in range(4):
                q=[]
                for da,db in((0,0),(1,0),(1,1),(0,1)):
                    k=(i*4+a+da,j*4+b_+db)
                    if k not in vi: vi[k]=len(vs); px,py=wpos(k[0]/4-.5,k[1]/4-.5); vs.append((px,py,WL)); cs.append((ford_(px,py),0,0,1))
                    q.append(vi[k])
                fs.append(q)
    o=mesh('water',vs,fs,WATER); at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c])
for (i,j),t in ty.items():      # 石の岸の運河と、上を歩ける城壁は、まっすぐなまま
    x,y=wpos(i,j); near=HARD and t not in 'WRQ' and any(ty.get((i+a,j+b_),'P') in 'WRQ' for a,b_ in((1,0),(-1,0),(0,1),(0,-1)))
    if HARD and t in 'WRQ':
        e=S/2*R2*2; mesh('top',[(x,y-e,-.95),(x+e,y,-.95),(x,y+e,-.95),(x-e,y,-.95)],[(0,1,2,3)],WATER)
    if t!='Y' and not near: continue
    h=2.7 if t=='Y' else hs[i,j]; nm=[]
    if t=='Y':
        g=20; vs=[];fs=[];cs=[]
        for a in range(g+1):
            for b_ in range(g+1): u=(a/g-.5)*S; v=(b_/g-.5)*S; vs.append((x+(u-v)*R2,y+(u+v)*R2,h)); cs.append((1,1,0,1))
        for a in range(g):
            for b_ in range(g): q=a*(g+1)+b_; fs.append((q,q+g+1,q+g+2,q+1))
        o=mesh('top',vs,fs,GRASS); at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c]); nm=[o.name]
    k=S/2-.01; ring=[(-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0)]; vs=[(x+(a-b_)*k*R2,y+(a+b_)*k*R2,h+z) for z in(-.02,-1.2,-4) for a,b_ in ring]; fs=[(l*8+q,l*8+(q+1)%8,(l+1)*8+(q+1)%8,(l+1)*8+q) for l in range(2) for q in range(8)]
    nm.append(mesh('side',vs,fs,VM['st']).name); t=='Y' and inside((i,j)) and rec('block',y,nm,(i,j))
"""+s[j:]
r("if h is None or t in 'WMRSQY' or road(x,y)[0]>.25: continue","if h is None or t in 'MY' or road(x,y)[0]>.45+.4*Z.random() or field(x,y)<.02: continue")
# 木・岩：その場所の地面の高さに置く。森はマス目に並ばないようにばらす
r("x,y=loc(i,j,u+Z.uniform(-.06,.06),v+Z.uniform(-.06,.06)); s*=Z.uniform(.86,1.1)","x,y=loc(i,j,u*1.12+Z.uniform(-.17,.17),v*1.12+Z.uniform(-.17,.17)); s*=Z.uniform(.72,1.18)")
r("n_=track(f,x,y,h,s*","n_=track(f,x,y,Hf(x,y)-.06*s,s*")
r("x,y=loc(i,j,math.cos(a)*.42,math.sin(a)*.42); n_=track(shrub,x,y,h,","d_=Z.uniform(.30,.62); x,y=loc(i,j,math.cos(a)*d_,math.sin(a)*d_); n_=track(shrub,x,y,Hf(x,y)-.04,")
r("sp=.05 if ins else .55;","sp=.17 if ins else .55;"); r("n_=crag(x,y,h,w*","n_=crag(x,y,Hf(x,y)-.45,w*")
r("else broad)(x,y,h,Z.uniform(.45,.75))","else broad)(x,y,Hf(x,y)-.05,Z.uniform(.45,.75))"); r("n_=track(conifer,x,y,h,Z.uniform(.42,.6))","n_=track(conifer,x,y,Hf(x,y)-.05,Z.uniform(.42,.6))")
r("n_=rock(x,y,h,s) if Z.random()<.6 else track(shrub,x,y,h,Z.uniform(.4,.8)); ins and rec('rock',y,n_)","n_=rock(x,y,Hf(x,y)-.06*s,s) if Z.random()<.6 else track(shrub,x,y,Hf(x,y)-.04,Z.uniform(.4,.8)); ins and field(x,y)>.05 and rec('rock',y,n_)")
# 建物・麦・葦
r("exec(open('/home/claude/proto/builds.py').read())","""b3=open('/home/claude/proto/builds.py').read()
def b3r(a,b):
    global b3; assert a in b3,a[:70]; b3=b3.replace(a,b)
b3r("def gh(x,y): return ch.get((round(x),round(NY-1-y)),0)","def gh(x,y):\\n    c=(round(x),round(NY-1-y)); return ch.get(c,0) if ty.get(c,'P') in 'YQ' or (HARD and ty.get(c,'P') in 'WR') else Hf(*at(x,y))-.02")
b3r("if max(abs(u),abs(w_))>.46: continue","X,Y=loc(x,NY-1-y,u,w_); f=field(X,Y)\\n                if f>-.02 or (f>-.13 and Z.random()<.35+f*2): continue\\n                z=Hf(X,Y)")
b3r("l=Z.uniform(.55,.95); dx=Z.uniform(-.05,.22)","l=Z.uniform(.55,.95)*(.62+.38*min(1,max(0,-f/.22))); dx=Z.uniform(-.05,.22)")
b3r("x,y=loc(i,j,(u*.95 if u else f)+Z.uniform(-.03,.03),(v*.95 if v else f)+Z.uniform(-.03,.03)); l=","x,y=loc(i,j,(u if u else f)+Z.uniform(-.30,.30),(v if v else f)+Z.uniform(-.30,.30)); z_=Hf(x,y)\\n                if not -1.15<z_<-.45: continue\\n                l=")
b3r("vs+=[(x-.04,y,-1),(x+.04,y,-1),(x+dx,y+Z.uniform(-.2,.2),-1+l)]","vs+=[(x-.04,y,z_),(x+.04,y,z_),(x+dx,y+Z.uniform(-.2,.2),z_+l)]")
exec(b3)""")
r("exec(open(f'/home/claude/proto/eps/e{EP}.py').read())","ep_=open(f'/home/claude/proto/eps/e{EP}.py').read(); exec(ep_ if EP=='8' else ep_.replace('z=-.95','z=-.62'))")
# 川は、まわりの山や丘に負けて途切れないように、かならず水面より低く掘る
r("ford_=fld(lambda i,j,t:t=='S',.45)","ford_=fld(lambda i,j,t:t=='S',.45); carve_=fld(lambda i,j,t:t in 'WRS' and not HARD,.42)")
r("    return float(Hs(x,y))+(n+.10*noise.noise((x*.35,y*.35,29)))*(1-min(1,flat_(x,y)*1.5))","    h=float(Hs(x,y))+(n+.10*noise.noise((x*.35,y*.35,29)))*(1-min(1,flat_(x,y)*1.5)); c=carve_(x,y)\n    if c>.02: c=max(0,min(1,(c-.30)/.45)); c=c*c*(3-2*c); h=h*(1-c)+min(h,-1.25)*c\n    return h")
r("exec(ep_ if EP=='8' else","ep_=re_.sub(r'def cy\\(x\\):.*','def cy(x): return 1.0',ep_); ep_=re_.sub(r'def ry\\(x\\):.*','def ry(x): return 14.5',ep_); exec(ep_ if EP=='8' else")
r("EP=sys.argv.pop(1)","import re as re_\nEP=sys.argv.pop(1)")
r("def plant(k,x,y,z,s):\n","def plant(k,x,y,z,s):\n    if HARD and any((kind(x+a,y+b) or 'P') in 'WRQ' for a,b in((0,0),(1.6,0),(-1.6,0),(0,1.6),(0,-1.6))): return\n")
r("w*Z.uniform(.9,1.12),q*big_*","w*(1.28 if ins and EP in '26' else 1)*Z.uniform(.9,1.12),(.88 if ins and EP in '26' else 1)*q*big_*")
# 出力
r("json.dump(dict(ids=","json.dump(dict(fl=FLT,hm=dict(n=4,w=NX*4+1,h=NY*4+1,v=[round(max(-.95,Hf(*wpos(a/4-.5,b/4-.5))),2) for b in range(NY*4+1) for a in range(NX*4+1)]),ids=")
r("cells=[[i,j,ch[i,j],ty[i,j]]","cells=[[i,j,round(max(-.95,ch[i,j]),2),ty[i,j]]")
s=s.replace("f'm{EP}_ids","f'n{EP}_ids")
open('/home/claude/proto/fmap5.py','w').write(s)
