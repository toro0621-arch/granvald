# 第2話以降の立体マップ。 python fmap.py <話> 幅 高さ サンプル 出力 [ids]
import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
import random
from mathutils import noise
import re as re_
EP=sys.argv.pop(1); W,H,smp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; GQ=.25 if smp<8 else 1.
reset(); MATS.clear(); CX,CY=-4.4,75.4; LW,LH=4800,2650; cam=scene((W,H),LW/(640/17.5/2),22,smp,(0,0,2.654)); cam.location=V(cam.location)+V((CX,CY,0))-V((0,math.cos(math.radians(22)),-math.sin(math.radians(22))))*260; cam.data.clip_end=4000; rn=random.Random(7)
C.scene.cycles.max_bounces=3
def nmat(n,c1,c2,sc,rough=.95,tex=None,tint=1):
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.15
    tc=N.new('ShaderNodeNewGeometry'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=sc; nz.inputs['Detail'].default_value=8; nz.inputs['Roughness'].default_value=.65
    cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.36; cr.color_ramp.elements[1].position=.64; cr.color_ramp.elements[0].color=(*c1,1); cr.color_ramp.elements[1].color=(*c2,1)
    L.new(tc.outputs['Position'],nz.inputs['Vector']); L.new(nz.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],b.inputs['Base Color']); return m,nt,b,cr,tc,nz
DIRT,nt,b,cr,tc,nz=nmat('dirt',(.075,.04,.02),(.26,.15,.075),1.3)
bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.4; nt.links.new(nz.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
# 草：マップの草地の絵＋むら＋踏み荒らした土
GRASS,nt,b,cr,tc,nz=nmat('grass',(.42,.46,.40),(.86,.80,.72),.28); N=nt.nodes; L=nt.links
mp=N.new('ShaderNodeVectorMath'); mp.operation='SCALE'; mp.inputs['Scale'].default_value=1/9; L.new(tc.outputs['Position'],mp.inputs[0]); im=N.new('ShaderNodeTexImage'); im.image=D.images.load('/home/claude/proto/grass.png'); L.new(mp.outputs[0],im.inputs['Vector'])
mu=N.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; L.new(im.outputs[0],mu.inputs[6]); L.new(cr.outputs[0],mu.inputs[7])
n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=.33; n2.inputs['Detail'].default_value=9; n2.inputs['Roughness'].default_value=.7; L.new(tc.outputs['Position'],n2.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.5; r.inputs[2].default_value=.6; L.new(n2.outputs[0],r.inputs[0])
n3=N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=3; n3.inputs['Detail'].default_value=6; L.new(tc.outputs['Position'],n3.inputs['Vector']); c3=N.new('ShaderNodeValToRGB'); c3.color_ramp.elements[0].color=(.15,.09,.045,1); c3.color_ramp.elements[1].color=(.38,.26,.14,1); L.new(n3.outputs[0],c3.inputs[0])
m2=N.new('ShaderNodeMix'); m2.data_type='RGBA'; L.new(r.outputs[0],m2.inputs[0]); L.new(mu.outputs[2],m2.inputs[6]); L.new(c3.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],b.inputs['Base Color'])
ROCK,nt,b,_,_,nz=nmat('rock',(.14,.13,.125),(.42,.4,.37),1.1)
LEAF=[nmat('l%d'%i,(.018*k,.06*k,.02*k),(.07*k,.2*k,.05*k),1.6)[0] for i,k in enumerate((.8,1.1))]; LEAF2=nmat('lb',(.04,.1,.015),(.17,.3,.05),1.5)[0]; BARK=nmat('bark',(.05,.03,.02),(.16,.1,.06),3)[0]
BL=[nmat('b%d'%i,c,c2,.7)[0] for i,(c,c2) in enumerate([((.065,.13,.025),(.15,.24,.055)),((.045,.09,.02),(.11,.18,.045))])]
def mesh(n,v,f,m,sm=False):
    me=D.meshes.new(n); me.from_pydata(v,[],f); me.materials.append(m); o=D.objects.new(n,me); C.scene.collection.objects.link(o)
    if sm: 
        for p in me.polygons: p.use_smooth=True
    return o

import itertools
NX,NY=24,28
S=6.2; R2=math.sqrt(.5); K=S*R2; Z=random.Random(598)
def wpos(i,j): return ((i-j)+1)*K,(i+j-16)*K           # i=東, j=11-南。北が左上、東が右上
def cellof(x,y): a=x/K-1; b=y/K+16; return (a+b)/2,(b-a)/2
nz_=lambda x,y,f,sd: noise.noise((x*f,y*f,sd))
exec(open('/home/claude/proto/epbase.py').read()); ep_=open(f'/home/claude/proto/eps6/e{EP}.py').read(); ep_=re_.sub(r'def cy\(x\):.*','def cy(x): return 1.0',ep_); ep_=re_.sub(r'def ry\(x\):.*','def ry(x): return 14.5',ep_); exec(ep_ if EP=='8' else ep_.replace('z=-.95','z=-.62')); MAP=[''.join(l) for l in MG]
assert len(MAP)==NY and all(len(l)==NX for l in MAP)
[print(l) for l in MAP]
hs={}; ty={}; HARD=EP=='8'; FLOW=EP in '38'; WK='canal' if HARD else 'river'; WL=-.95 if HARD else -.62
def hraw(i,j):      # なめらかにする前の、マスの高さ
    x,y=i,NY-1-j; t=ty[i,j]; g=ground(x,y)
    if t in 'WR': return 0 if HARD else -1.45
    if t in 'QS': return 0 if HARD else -1.25
    return g+(2.3 if t=='M' and cragk(x,y)>0 else 0)
for i in range(-60,90):
    for j in range(-60,90):
        x,y=wpos(i,j)
        if abs(x-CX)>140 or y>296 or y<-150: continue
        ty[i,j]=typ(i,j); hs[i,j]=hraw(i,j)
import numpy as np
QN=8; I0,J0=-61,-61; NG=152                      # 水面の高さ、1マスを何等分して持つか
_g=np.full((NG,NG),np.nan)
for (i,j),h in hs.items(): _g[i-I0,j-J0]=h
for _ in range(40):                                        # 画面の外は、となりの高さで埋める
    m_=np.isnan(_g)
    if not m_.any(): break
    p_=np.pad(_g,1,constant_values=np.nan); q_=np.stack([p_[:-2,1:-1],p_[2:,1:-1],p_[1:-1,:-2],p_[1:-1,2:]])
    import warnings; warnings.simplefilter('ignore'); _g=np.where(m_,np.nanmean(q_,0),_g)
_g=np.nan_to_num(_g); _u=np.repeat(np.repeat(_g,QN,0),QN,1)
def _bl(a,sg):
    n=int(sg*3); k=np.exp(-.5*(np.arange(-n,n+1)/sg)**2); k/=k.sum()
    for ax in(0,1): a=np.apply_along_axis(lambda v:np.convolve(np.pad(v,n,mode='edge'),k,'valid'),ax,a)
    return a
_u=.55*_bl(_u,QN*.62)+.45*_bl(_u,QN*1.25)                   # 1マスより少し広くならす
def Hs(x,y):
    a,b=cellof(x,y); a=(a+.5-I0)*QN-.5; b=(b+.5-J0)*QN-.5; a=max(0,min(NG*QN-1.01,a)); b=max(0,min(NG*QN-1.01,b)); i,j=int(a),int(b); u,v=a-i,b-j
    return _u[i,j]*(1-u)*(1-v)+_u[i+1,j]*u*(1-v)+_u[i,j+1]*(1-u)*v+_u[i+1,j+1]*u*v
def fld(f,sg):     # マスの印を、なめらかな 0〜1 の面にする
    a=np.zeros((NG,NG)); 
    for (i,j),t in ty.items(): a[i-I0,j-J0]=1. if f(i,j,t) else 0.
    a=_bl(np.repeat(np.repeat(a,QN,0),QN,1),QN*sg)
    def g(x,y):
        a_,b=cellof(x,y); p=int(max(0,min(NG*QN-1,(a_+.5-I0)*QN))); q=int(max(0,min(NG*QN-1,(b+.5-J0)*QN))); return float(a[p,q])
    return g
inside=lambda c:0<=c[0]<NX and 0<=c[1]<NY
flat_=fld(lambda i,j,t:t in 'CHDBEXGVNYQ' or (t in 'WR' and HARD) or (EP in '78' and inside((i,j))),1.0); wet_=fld(lambda i,j,t:t in 'WRS',.9); ford_=fld(lambda i,j,t:t=='S',.45); carve_=fld(lambda i,j,t:t in 'WRS' and not HARD,.42)
def Hf(x,y):       # 地面の高さ。建物・壁のまわりは、傾かないように平らに寄せる
    n=1.35*noise.noise((x*.036,y*.036,17))+.42*noise.noise((x*.11,y*.11,23)); n=n if n>-.2 else -.2+(n+.2)*.35
    h=float(Hs(x,y))+(n+.10*noise.noise((x*.35,y*.35,29)))*(1-min(1,flat_(x,y)*1.5)); c=carve_(x,y)
    if c>.02: c=max(0,min(1,(c-.26)/.62)); c=c**1.25*(2.2-1.2*c) if c<1 else 1; f_=ford_(x,y); h=h*(1-c)+min(h,-2.1*(1-f_)-.95*f_+.18*noise.noise((x*.5,y*.5,61)))*c
    return h
for (i,j) in hs: hs[i,j]=Hf(*wpos(i,j))
ch=dict(hs)        # 機体が立つ高さ（橋は水の上、城壁は上）
for c_,t_ in ty.items():
    if t_=='Q': ch[c_]=.35
    if t_=='Y': ch[c_]=2.7
    if HARD and t_ in 'WR': ch[c_]=-.95
FLT='WRQ' if HARD else 'Y'       # ページで、平らなマスとして扱う種類
def height(x,y):
    a,b=cellof(x,y); c=(round(a),round(b))
    if c not in hs or (HARD and ty[c] in 'WRQ'): return None
    h=Hf(x,y); return None if not HARD and h<WL+.12 and wet_(x,y)>.02 else h
FLD=list(globals().get('WO',[])) if EP in '1347' else []
def field(x,y):      # 麦畑のふちまでの距離（マス。内側が負）。角を大きく丸めて、ふちをゆらす
    a,b=cellof(x,y); gy=NY-1-b; best=9
    for x0,x1,y0,y1 in FLD:
        cx,cy=(x0+x1)/2,(y0+y1)/2; hx,hy=(x1-x0+1)/2,(y1-y0+1)/2
        if abs(a-cx)>hx+1.5 or abs(gy-cy)>hy+1.5: continue
        r=min(hx,hy)*.72; qx,qy=abs(a-cx)-hx+r,abs(gy-cy)-hy+r; best=min(best,math.hypot(max(0,qx),max(0,qy))+min(0,max(qx,qy))-r)
    return best if best>2 else best+.17+.20*noise.noise((x*.13,y*.13,44))+.09*noise.noise((x*.45,y*.45,45))
def road0_(x,y):     # 道と、土・石畳の広場：(土, 石畳)。ふちは広くぼかし、はしは丸く消える
    a,b=cellof(x,y); gy=NY-1-b; cl=lambda v:max(0,min(1,v)); m=g=0; wa=.22*noise.noise((x*.10,y*.10,3)); wb=.22*noise.noise((x*.10,y*.10,8)); w1=.060*noise.noise((x*.32,y*.32,5))+.030*noise.noise((x*1.0,y*1.0,15))
    for w,c,p in ROADS:
        d=rdist(a+(0 if c else wa),gy+(0 if c else wb),p)+w1; m=max(m,1-cl((d-w+.05)/.21))
        if c: g=max(g,1-cl((d-w+.08)/.17))
    n=.30*noise.noise((x*.28,y*.28,5))
    for x0,x1,y0,y1,c in YARDS:
        cx,cy_=(x0+x1)/2,(y0+y1)/2; hx,hy=(x1-x0+1)/2,(y1-y0+1)/2; q=min(hx,hy,1.4)*(.35 if c else .8); u,v=abs(a-cx)-hx+q,abs(gy-cy_)-hy+q; d=math.hypot(max(0,u),max(0,v))+min(0,max(u,v))-q+w1+(n if not c else n*.25); m=max(m,1-cl((d+.08)/.30))
        if c: g=max(g,1-cl((d+.10)/.17))
    return cl(m),cl(g)


APR_=(([] if EP=='8' else list(globals().get('HS',[])))+list(globals().get('HO',[]))); FP_=[]
def _near(h):
    b=(9,None); 
    for k in range(48):
        for d in(.6,.9,1.2,1.6,2.0,2.5,3.0,3.6,4.3):
            if d>=b[0]: break
            p=(h[0]+math.cos(k*.1309)*d,h[1]+math.sin(k*.1309)*d); i_,j_=p[0],NY-1-p[1]
            if road0_(*wpos(i_,j_))[0]>.8 and not any(o!=h and math.hypot(p[0]-o[0],p[1]-o[1])<.6 for o in APR_): b=(d,p); break
    return b[1]
def road(x,y):
    m,g=road0_(x,y); a,b=cellof(x,y); gy=NY-1-b; w=.10*noise.noise((x*.4,y*.4,15))+.06*noise.noise((x*1.1,y*1.1,25))
    for h in APR_:
        if abs(a-h[0])>5 or abs(gy-h[1])>5: continue
        d=math.hypot(a-h[0],gy-h[1])+w; m=max(m,.86*max(0,min(1,(.74-d)/.22)))
    for p,q in FP_:
        dx,dy=q[0]-p[0],q[1]-p[1]; t=max(0,min(1,((a-p[0])*dx+(gy-p[1])*dy)/(dx*dx+dy*dy))); d=math.hypot(a-p[0]-dx*t,gy-p[1]-dy*t)+w*.7; m=max(m,.80*max(0,min(1,(.20-d)/.13)))
    return m,g
def rclear(x,y):      # 木を立てない所：道の上と、道をかくす手前。麦畑の中とふち
    if field(x,y)<.16 or field(x,y+2.0)<-.04 or field(x,y+3.6)<-.25: return False
    return not any(road0_(x+a,y+b)[0]>.10 for a,b in((0,0),(1.0,0),(-1.0,0),(0,1.2),(0,-.9),(0,2.4)))

def kind(x,y): a,b=cellof(x,y); return ty.get((round(a),round(b)))
# 草地の材質に、道と石畳を足す
nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; old=bs.inputs['Base Color'].links[0].from_socket
_g=N.new('ShaderNodeNewGeometry')
for sc_,d_,lo_,hi_,c0_,c1_ in((.022,3,.36,.66,(.70,.86,.66,1),(1.22,1.10,.80,1)),(.085,5,.34,.68,(.84,.94,.86,1),(1.10,1.04,.92,1))):
    q_=N.new('ShaderNodeTexNoise'); q_.inputs['Scale'].default_value=sc_; q_.inputs['Detail'].default_value=d_; L.new(_g.outputs['Position'],q_.inputs['Vector']); w_=N.new('ShaderNodeValToRGB'); w_.color_ramp.elements[0].position=lo_; w_.color_ramp.elements[1].position=hi_; w_.color_ramp.elements[0].color=c0_; w_.color_ramp.elements[1].color=c1_; L.new(q_.outputs[0],w_.inputs[0]); m_=N.new('ShaderNodeMix'); m_.data_type='RGBA'; m_.blend_type='MULTIPLY'; m_.inputs[0].default_value=1; L.new(old,m_.inputs[6]); L.new(w_.outputs[0],m_.inputs[7]); old=m_.outputs[2]
at=N.new('ShaderNodeVertexColor'); at.layer_name='c'; sp=N.new('ShaderNodeSeparateColor'); L.new(at.outputs[0],sp.inputs[0]); ps=N.new('ShaderNodeNewGeometry')
n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=2.2; n1.inputs['Detail'].default_value=8; L.new(ps.outputs['Position'],n1.inputs['Vector']); c1=N.new('ShaderNodeValToRGB'); c1.color_ramp.elements[0].position=.3; c1.color_ramp.elements[1].position=.7; c1.color_ramp.elements[0].color=(.17,.105,.055,1); c1.color_ramp.elements[1].color=(.40,.28,.16,1); L.new(n1.outputs[0],c1.inputs[0])
vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=2.1; L.new(ps.outputs['Position'],vo.inputs['Vector']); vc=N.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value=2.1; L.new(ps.outputs['Position'],vc.inputs['Vector']); hs_=N.new('ShaderNodeSeparateColor'); L.new(vc.outputs['Color'],hs_.inputs[0])
cr2=N.new('ShaderNodeValToRGB'); cr2.color_ramp.elements[0].color=(.15,.145,.14,1); cr2.color_ramp.elements[1].color=(.38,.37,.35,1); L.new(hs_.outputs[0],cr2.inputs[0]); ed=N.new('ShaderNodeMapRange'); ed.inputs[1].default_value=.02; ed.inputs[2].default_value=.09; L.new(vo.outputs['Distance'],ed.inputs[0])
def mixn(f,a,b): m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(f,m.inputs[0]); (L.new(a,m.inputs[6]) if hasattr(a,'links') else setattr(m.inputs[6],'default_value',a)); L.new(b,m.inputs[7]); return m.outputs[2]
def fuz(sock,rnd,k,lo=.38,hi=.62):      # sock＋(rnd-0.5)*k を、lo〜hi で切りかえる
    q=N.new('ShaderNodeMath'); q.operation='SUBTRACT'; L.new(rnd,q.inputs[0]); q.inputs[1].default_value=.5; p=N.new('ShaderNodeMath'); p.operation='MULTIPLY_ADD'; L.new(q.outputs[0],p.inputs[0]); p.inputs[1].default_value=k; L.new(sock,p.inputs[2]); z=N.new('ShaderNodeMapRange'); z.interpolation_type='SMOOTHSTEP'; z.inputs[1].default_value=lo; z.inputs[2].default_value=hi; L.new(p.outputs[0],z.inputs[0]); return z.outputs[0]
fz=N.new('ShaderNodeTexNoise'); fz.inputs['Scale'].default_value=1.15; fz.inputs['Detail'].default_value=9; fz.inputs['Roughness'].default_value=.72; L.new(ps.outputs['Position'],fz.inputs['Vector'])
mR=fuz(sp.outputs[0],fz.outputs[0],2.2,.30,.70); mG=fuz(sp.outputs[1],hs_.outputs[1],.78,.46,.54)
cob=mixn(ed.outputs[0],(.07,.055,.04,1),cr2.outputs[0]); a1=mixn(mR,old,c1.outputs[0]); a2=mixn(mG,a1,cob); L.new(a2,bs.inputs['Base Color'])
hm=N.new('ShaderNodeMath'); hm.operation='MULTIPLY'; L.new(ed.outputs[0],hm.inputs[0]); L.new(mG,hm.inputs[1]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.12; L.new(hm.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],bs.inputs['Normal'])
# 岩山：段々の割れ目と、上を向いた面の苔
CRAG,nt,b,cr,tc,nz=nmat('crag',(.075,.070,.072),(.37,.35,.32),.42); N=nt.nodes; L=nt.links; nz.inputs['Roughness'].default_value=.75
wv=N.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value=1.5; wv.inputs['Detail'].default_value=7; L.new(tc.outputs['Position'],wv.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=.4; L.new(wv.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Normal'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.72; mr.inputs[2].default_value=.93; L.new(sx.outputs[2],mr.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(mr.outputs[0],mu.inputs[0]); L.new(nz.outputs[0],mu.inputs[1]); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=1.35; mm.use_clamp=True; L.new(mu.outputs[0],mm.inputs[0]); m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(mm.outputs[0],m.inputs[0]); L.new(cr.outputs[0],m.inputs[6]); m.inputs[7].default_value=(.075,.125,.03,1); L.new(m.outputs[2],b.inputs['Base Color'])
WATER,nt,b,cr,tc,nz=nmat('water',(.008,.055,.11),(.02,.115,.17),.12,rough=.09); b.inputs['Specular IOR Level'].default_value=.6; w1=nt.nodes.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=1.5; w1.inputs['Detail'].default_value=4; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.6,1.9,1); nt.links.new(tc.outputs['Position'],mp.inputs[0]); nt.links.new(mp.outputs[0],w1.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.2; nt.links.new(w1.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
FORD,nt,b,cr,tc,nz=nmat('ford',(.10,.15,.13),(.34,.33,.25),1.1,rough=.12); b.inputs['Specular IOR Level'].default_value=.5; w1=nt.nodes.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=1.8; nt.links.new(tc.outputs['Position'],w1.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.3; bp.inputs['Distance'].default_value=.2; nt.links.new(w1.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
IDS=[]      # (種類, 奥行き y, 物の名前, マス)
def rec(k,y,names,c=None): IDS.append((k,y,names,c))
from trees import *
b3=open('/home/claude/proto/builds.py').read()
def b3r(a,b):
    global b3; assert a in b3,a[:70]; b3=b3.replace(a,b)
b3r("def gh(x,y): return ch.get((round(x),round(NY-1-y)),0)","def gh(x,y):\n    c=(round(x),round(NY-1-y)); return ch.get(c,0) if ty.get(c,'P') in 'YQ' or (HARD and ty.get(c,'P') in 'WR') else Hf(*at(x,y))-.02")
b3r("if max(abs(u),abs(w_))>.46: continue","X,Y=loc(x,NY-1-y,u,w_); f=field(X,Y)\n                if f>-.02 or (f>-.13 and Z.random()<.35+f*2): continue\n                z=Hf(X,Y)")
b3r("l=Z.uniform(.55,.95); dx=Z.uniform(-.05,.22)","l=Z.uniform(.55,.95)*(.62+.38*min(1,max(0,-f/.22))); dx=Z.uniform(-.05,.22)")
b3r("x,y=loc(i,j,(u*.95 if u else f)+Z.uniform(-.03,.03),(v*.95 if v else f)+Z.uniform(-.03,.03)); l=","x,y=loc(i,j,(u if u else f)+Z.uniform(-.30,.30),(v if v else f)+Z.uniform(-.30,.30)); z_=Hf(x,y)\n                if not -1.15<z_<-.45: continue\n                l=")
b3r("vs+=[(x-.04,y,-1),(x+.04,y,-1),(x+dx,y+Z.uniform(-.2,.2),-1+l)]","vs+=[(x-.04,y,z_),(x+.04,y,z_),(x+dx,y+Z.uniform(-.2,.2),z_+l)]")
exec(b3)
# ---- 地面 ----
nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; o_=bs.inputs['Base Color'].links[0].from_socket
rk=N.new('ShaderNodeTexNoise'); rk.inputs['Scale'].default_value=.42; rk.inputs['Detail'].default_value=8; rk.inputs['Roughness'].default_value=.75; L.new(ps.outputs['Position'],rk.inputs['Vector']); rc=N.new('ShaderNodeValToRGB'); rc.color_ramp.elements[0].position=.36; rc.color_ramp.elements[1].position=.64; rc.color_ramp.elements[0].color=(.075,.070,.072,1); rc.color_ramp.elements[1].color=(.37,.35,.32,1); L.new(rk.outputs[0],rc.inputs[0]); L.new(mixn(fuz(sp.outputs[2],rk.outputs[0],1.6,.35,.65),o_,rc.outputs[0]),bs.inputs['Base Color'])
for h_ in APR_:
    p_=_near(h_)
    if p_: FP_.append((h_,p_))
print('小道',len(FP_),flush=True)
BURN_=[]
def burn_(x,y):
    if not BURN_: return 0
    a,b=cellof(x,y); return max(0,min(1,max((.95+.25*noise.noise((x*.5,y*.5,9))-math.hypot(a-p,NY-1-b-q))/.45 for p,q in BURN_)))
wetv=[]; gq=5 if smp<8 else 14; vi={}; vs=[]; fs=[]; cs=[]; sm_=lambda v,a,b:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
for (i,j) in hs:
    if HARD and ty[i,j] in 'WRQ': continue
    g=gq if inside((i,j)) or gq<6 or (nearroad(i,NY-1-j) and not(EP=='8' and i<0)) else 8
    for a in range(g):
        for b_ in range(g):
            q=[]
            for da,db in((0,0),(1,0),(1,1),(0,1)):
                u=i-.5+(a+da)/g; v=j-.5+(b_+db)/g; k=(round(u*280),round(v*280))
                if k not in vi:
                    px,py=wpos(u,v); h=Hf(px,py); r_,c_=road(px,py); r_=max(r_,(1-max(0,min(1,(field(px,py)-.02)/.24)))*.95)
                    mr_=0
                    for uu,vv in((.30,0),(-.30,0),(0,.30),(0,-.30),(0,0)): mr_+=(ty.get((round(u+uu),round(v+vv)))=='M')*.2
                    mr_=sm_(mr_+.45*noise.noise((px*.35,py*.35,3)),.45,.75); st_=math.hypot(Hf(px+.6,py)-h,Hf(px,py+.6)-h)/.6; mr_=max(mr_,sm_(st_+.12*noise.noise((px*.4,py*.4,31)),.50,.80)*(wet_(px,py)<.05)); r_*=1-mr_; c_*=1-mr_
                    sh_=0 if HARD else (1-sm_(h+.25*noise.noise((px*.5,py*.5,12)),WL+.05,WL+.62))*min(1,wet_(px,py)*4)
                    wetv.append(max(burn_(px,py),0 if HARD else (1-sm_(h+.10*noise.noise((px*.9,py*.9,19)),WL+.10,WL+.40))*min(1,wet_(px,py)*4)*(.30+.70*sm_(h,WL-.45,WL-.05)))); vi[k]=len(vs); vs.append((px,py,h-.05*r_+.05*noise.noise((px*.6,py*.6,7))*(1-min(1,flat_(px,py)*1.5))+mr_*.25*noise.noise((px*.7,py*.7,2)))); cs.append((max(r_,sh_),c_*(1-sh_),mr_,1))
                q.append(vi[k])
            fs.append(q)
nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; o_=bs.inputs['Base Color'].links[0].from_socket; aw=N.new('ShaderNodeVertexColor'); aw.layer_name='w'; aws=N.new('ShaderNodeSeparateColor'); L.new(aw.outputs[0],aws.inputs[0]); mw=N.new('ShaderNodeMix'); mw.data_type='RGBA'; mw.blend_type='MULTIPLY'; L.new(aws.outputs[0],mw.inputs[0]); L.new(o_,mw.inputs[6]); mw.inputs[7].default_value=(.36,.34,.32,1); 
def bed_(sc_,lo,hi,sd):
    p=N.new('ShaderNodeNewGeometry'); q=N.new('ShaderNodeMapping'); q.inputs['Location'].default_value=(sd,sd,0); q.inputs['Scale'].default_value=(1,1,0); L.new(p.outputs['Position'],q.inputs[0]); v1=N.new('ShaderNodeTexVoronoi'); v1.inputs['Scale'].default_value=sc_; L.new(q.outputs[0],v1.inputs['Vector']); v2=N.new('ShaderNodeTexVoronoi'); v2.feature='DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value=sc_; L.new(q.outputs[0],v2.inputs['Vector']); e=N.new('ShaderNodeSeparateColor'); L.new(v1.outputs['Color'],e.inputs[0]); c=N.new('ShaderNodeValToRGB'); W_=c.color_ramp.elements; W_[0].color=(*lo,1); W_[1].color=(*hi,1); x=W_.new(.5); x.color=(.29,.25,.19,1); L.new(e.outputs[0],c.inputs[0]); m=N.new('ShaderNodeMapRange'); m.interpolation_type='SMOOTHSTEP'; m.inputs[1].default_value=.50; m.inputs[2].default_value=.38; L.new(v1.outputs['Distance'],m.inputs[0]); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=sc_*2.2; L.new(q.outputs[0],w.inputs['Vector']); ad=N.new('ShaderNodeMix'); ad.data_type='VECTOR'; ad.inputs[0].default_value=.10; L.new(q.outputs[0],ad.inputs[4]); L.new(w.outputs[1],ad.inputs[5]); L.new(ad.outputs[1],v1.inputs['Vector']); sd_=N.new('ShaderNodeMapRange'); sd_.inputs[1].default_value=.02; sd_.inputs[2].default_value=.48; sd_.inputs[3].default_value=1.22; sd_.inputs[4].default_value=.55; L.new(v1.outputs['Distance'],sd_.inputs[0]); sv=N.new('ShaderNodeVectorMath'); sv.operation='SCALE'; L.new(c.outputs[0],sv.inputs[0]); L.new(sd_.outputs[0],sv.inputs['Scale']); return sv.outputs[0],m.outputs[0],e.outputs[1]
c_a,m_a,k_a=bed_(.80,(.10,.105,.115),(.46,.44,.40),3.); c_b,m_b,k_b=bed_(1.9,(.15,.14,.125),(.40,.36,.30),9.)
def gt(a,t): q=N.new('ShaderNodeMath'); q.operation='GREATER_THAN'; L.new(a,q.inputs[0]); q.inputs[1].default_value=t; return q.outputs[0]
def ml(a,b): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(a,q.inputs[0]); L.new(b,q.inputs[1]); return q.outputs[0]
sm1=mixn(m_b,(.175,.145,.10,1),c_b); big=mixn(ml(m_a,gt(k_a,.45)),(.1,.1,.1,1),c_a); q=big.node; L.new(sm1,q.inputs[6]); fin=mixn(aws.outputs[1],(0,0,0,1),big); L.new(mw.outputs[2],fin.node.inputs[6]); L.new(fin,bs.inputs['Base Color']); rg=N.new('ShaderNodeMapRange'); rg.inputs[3].default_value=.95; rg.inputs[4].default_value=.30; L.new(aws.outputs[0],rg.inputs[0]); L.new(rg.outputs[0],bs.inputs['Roughness'])
o=mesh('land',vs,fs,GRASS,True); at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c]); a2_=o.data.color_attributes.new('w','FLOAT_COLOR','POINT'); a2_.data.foreach_set('color',[q for c,v in zip(wetv,vs) for q in(c,0 if HARD else (sm_(WL-v[2],.0,.22) if wet_(v[0],v[1])>.02 else 0),0,1)]); print('地面',len(vs),flush=True)
v2_=[];f2_=[]
for (i,j) in hs:
    if HARD and ty[i,j] in 'WRQ': continue
    for a_ in range(4):
        for b_ in range(4):
            k=len(v2_)
            for da,db in((0,0),(1,0),(1,1),(0,1)): px,py=wpos(i-.5+(a_+da)/4,j-.5+(b_+db)/4); v2_.append((px,py,Hf(px,py)-.09-(0 if HARD or wet_(px,py)<.02 else 1.2)))
            f2_.append((k,k+1,k+2,k+3))
o2_=mesh('under',v2_,f2_,GRASS); del v2_,f2_
del vi,vs,fs,cs
WC_=[c for c,t in ty.items() if t in 'WRSQ']
if WC_:      # 深さのある水：浅い所は底が透け、深い所は濃い。岸に細い波、川は流れの向きにさざ波
    WT=D.materials.new('water2'); WT.use_nodes=True; nt=WT.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; ou=[x for x in N if x.type=='OUTPUT_MATERIAL'][0]
    def nd(t,**k): x=N.new('ShaderNode'+t); [setattr(x,a,v) for a,v in k.items()]; return x
    def math_(op,a,b_=None,c=None,cl=False):
        x=nd('Math',operation=op); x.use_clamp=cl
        for q,v in enumerate((a,b_,c)):
            if v is None: continue
            (L.new(v,x.inputs[q]) if hasattr(v,'links') else setattr(x.inputs[q],'default_value',v))
        return x.outputs[0]
    geo=nd('NewGeometry'); va=nd('VertexColor',layer_name='c'); sc=nd('SeparateColor'); L.new(va.outputs[0],sc.inputs[0]); dep=sc.outputs[0]; frd=sc.outputs[1]      # 0〜1：深さ、浅瀬
    fl=nd('Mapping'); fl.inputs['Rotation'].default_value=(0,0,math.radians(-45)); fl.inputs['Scale'].default_value=(.30,1.25,1) if FLOW else (.8,.9,1); L.new(geo.outputs['Position'],fl.inputs[0])
    def nz2(sc_,det=5,ds=0,src=None): x=nd('TexNoise'); x.inputs['Scale'].default_value=sc_; x.inputs['Detail'].default_value=det; x.inputs['Distortion'].default_value=ds; L.new(src or fl.outputs[0],x.inputs['Vector']); return x.outputs[0]
    n1=nz2(.75,6,.8); n2=nz2(2.6,4,.6); n3=nz2(.12,3,.4)
    # 色：浅い＝明るい青緑、深い＝濃い青緑
    cr=nd('ValToRGB'); E_=cr.color_ramp.elements; E_[0].position=0; E_[0].color=(.17,.29,.24,1); E_[1].position=1; E_[1].color=(.007,.045,.062,1); e=E_.new(.35); e.color=(.045,.15,.145,1); e=E_.new(.65); e.color=(.014,.078,.092,1); L.new(math_('ADD',dep,math_('MULTIPLY',math_('SUBTRACT',n3,.5),.35),cl=True),cr.inputs[0])
    # 波：岸ぎわの細い白い線と、浅瀬の白波
    e1=math_('ADD',dep,math_('MULTIPLY',math_('SUBTRACT',nz2(.9,6,1.2,geo.outputs['Position']),.5),.22)); sh1=nd('MapRange',interpolation_type='SMOOTHSTEP'); sh1.inputs[1].default_value=.040; sh1.inputs[2].default_value=.012; sh1.inputs[3].default_value=0; sh1.inputs[4].default_value=1; L.new(e1,sh1.inputs[0])
    brk=nd('MapRange',interpolation_type='SMOOTHSTEP'); brk.inputs[1].default_value=.42; brk.inputs[2].default_value=.60; L.new(nz2(.45,4,.5,geo.outputs['Position']),brk.inputs[0])
    rf=nd('MapRange',interpolation_type='SMOOTHSTEP'); rf.inputs[1].default_value=.60; rf.inputs[2].default_value=.72; L.new(nz2(1.5,7,1.5),rf.inputs[0]); rif=math_('MULTIPLY',rf.outputs[0],math_('MULTIPLY',frd,.75)); foam=math_('MULTIPLY',0.0,math_('MULTIPLY',sh1.outputs[0],math_('MULTIPLY',brk.outputs[0],.62))) if 0 else math_('MULTIPLY',rif,0.0)
    mf=nd('Mix',data_type='RGBA'); L.new(foam,mf.inputs[0]); L.new(cr.outputs[0],mf.inputs[6]); mf.inputs[7].default_value=(.80,.86,.86,1); L.new(mf.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.055; b.inputs['IOR'].default_value=1.33; b.inputs['Specular IOR Level'].default_value=0.0
    hgt=math_('ADD',math_('MULTIPLY',n1,1.0),math_('MULTIPLY',n2,.32)); bp=nd('Bump'); bp.inputs['Strength'].default_value=.11; bp.inputs['Distance'].default_value=.12; L.new(hgt,bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    tr=nd('BsdfTransparent'); tc_=nd('ValToRGB'); T_=tc_.color_ramp.elements; T_[0].position=0; T_[0].color=(.93,.98,.95,1); T_[1].position=1; T_[1].color=(.055,.33,.37,1); e=T_.new(.35); e.color=(.62,.88,.83,1); e=T_.new(.7); e.color=(.20,.58,.59,1); L.new(dep,tc_.inputs[0])
    wq=nd('VectorMath',operation='ADD'); wn=nd('TexNoise'); wn.inputs['Scale'].default_value=.6; L.new(geo.outputs['Position'],wn.inputs['Vector']); L.new(geo.outputs['Position'],wq.inputs[0]); L.new(wn.outputs[1],wq.inputs[1]); cv=nd('TexVoronoi',feature='SMOOTH_F1'); cv.inputs['Scale'].default_value=.62; cv.inputs['Smoothness'].default_value=.35; L.new(wq.outputs[0],cv.inputs['Vector']); ca=nd('MapRange',interpolation_type='SMOOTHSTEP'); ca.inputs[1].default_value=.42; ca.inputs[2].default_value=.80; ca.inputs[3].default_value=1.0; ca.inputs[4].default_value=1.06; L.new(cv.outputs['Distance'],ca.inputs[0])
    vm=nd('VectorMath',operation='SCALE'); L.new(tc_.outputs[0],vm.inputs[0]); L.new(ca.outputs[0],vm.inputs['Scale']); L.new(vm.outputs[0],tr.inputs[0]); mx=nd('MixShader'); al=nd('MapRange',interpolation_type='SMOOTHSTEP'); al.inputs[1].default_value=0; al.inputs[2].default_value=1.0; al.inputs[3].default_value=.0; al.inputs[4].default_value=.16; L.new(dep,al.inputs[0]); L.new(math_('MAXIMUM',al.outputs[0],foam),mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(b.outputs[0],mx.inputs[2]); gl=nd('BsdfAnisotropic') if False else nd('BsdfGlossy' if hasattr(bpy.types,'ShaderNodeBsdfGlossy') else 'BsdfAnisotropic'); gl.inputs['Roughness'].default_value=.02; gl.inputs['Color'].default_value=(.50,.62,.70,1); L.new(bp.outputs[0],gl.inputs['Normal']); fr_=nd('Fresnel'); fr_.inputs['IOR'].default_value=1.42; L.new(bp.outputs[0],fr_.inputs['Normal']); mg=nd('MixShader'); L.new(math_('MULTIPLY',math_('MULTIPLY',fr_.outputs[0],1.9 if WK=='canal' else 1.18,cl=True),math_('SUBTRACT',1.0,foam)),mg.inputs[0]); L.new(mx.outputs[0],mg.inputs[1]); L.new(gl.outputs[0],mg.inputs[2]); L.new(mg.outputs[0],ou.inputs[0])
    if WK=='lake': T_[len(T_)-1].color=(.028,.27,.33,1); gl.inputs['Color'].default_value=(.36,.56,.66,1)
    if WK=='canal': al.inputs[3].default_value=al.inputs[4].default_value=1.0; [setattr(e,'color',(.004,.016,.028,1)) for e in E_]; gl.inputs['Color'].default_value=(.75,.82,.95,1); bp.inputs['Strength'].default_value=.07
    C.scene.cycles.transparent_max_bounces=6
    A_=set(WC_) if WK=='canal' else {(i+a,j+b_) for i,j in WC_ for a in(-1,0,1) for b_ in(-1,0,1)}; vs=[];fs=[];cs=[]; vi={}; g_=6 if smp<8 else 12
    for (i,j) in A_:
        for a in range(g_):
            for b_ in range(g_):
                q=[]
                for da,db in((0,0),(1,0),(1,1),(0,1)):
                    k=(i*g_+a+da,j*g_+b_+db)
                    if k not in vi: vi[k]=len(vs); px,py=wpos(k[0]/g_-.5,k[1]/g_-.5); vs.append((px,py,WL)); cs.append((1 if WK=='canal' else max(0,min(1,(WL-Hf(px,py))/1.7)),ford_(px,py),1,1))
                    q.append(vi[k])
                fs.append(q)
    o=mesh('water',vs,fs,WT); o.visible_shadow=False; at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c])
for (i,j),t in ty.items():      # 石の岸の運河と、上を歩ける城壁は、まっすぐなまま
    x,y=wpos(i,j); near=HARD and t not in 'WRQ' and any(ty.get((i+a,j+b_),'P') in 'WRQ' for a,b_ in((1,0),(-1,0),(0,1),(0,-1)))
    if 0:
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
    k=S/2-.01; ring=[(-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0)]; vs=[(x+(a-b_)*k*R2,y+(a+b_)*k*R2,h+z) for z in((-.02 if t=='Y' else -.34),-1.2,-4) for a,b_ in ring]; fs=[(l*8+q,l*8+(q+1)%8,(l+1)*8+(q+1)%8,(l+1)*8+q) for l in range(2) for q in range(8)]
    nm.append(mesh('side',vs,fs,VM['st']).name); t=='Y' and inside((i,j)) and rec('block',y,nm,(i,j))
# ---- 草の葉 ----
for bi,n in((0,int(620000*GQ)),(1,int(360000*GQ))):
    vs=[];fs=[]
    for _ in range(n):
        x=Z.uniform(CX-136,CX+136); y=Z.uniform(-140,215); h=height(x,y); t=kind(x,y)
        if h is None or t in 'MY' or road(x,y)[0]>.45+.4*Z.random() or field(x,y)<.02: continue
        if noise.noise((x*.33,y*.33,1))>.12 and Z.random()<.8: continue
        L_=Z.uniform(.12,.34)*(1.5 if Z.random()<.06 else 1); a=Z.uniform(0,6.28); w=.045; dx,dy=math.cos(a)*w,math.sin(a)*w; k=len(vs); vs+=[(x-dx,y-dy,h),(x+dx,y+dy,h),(x+Z.uniform(-.12,.12),y+Z.uniform(-.12,.12),h+L_)]; fs.append((k,k+1,k+2))
    mesh('blades',vs,fs,BL[bi])
CHIM=[]
RK=[]      # 石は12種類を先に作って使い回す（1つずつ作ると物が増えるほど遅くなる）
for q_ in range(12):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=C.object; sd=Z.uniform(0,99)
    for v in o.data.vertices: q=v.co.copy(); v.co=q*(1+.55*noise.noise(q*1.1+V((sd,0,0)))+.18*noise.noise(q*3+V((sd,0,0)))+.07*noise.noise(q*7))
    o.data.materials.append(CRAG); RK.append(o.data); D.objects.remove(o)
def NOPL(x,y):
    a,b=cellof(x,y); f=globals().get('NOTREE'); return bool(f and f(a,NY-1-b))
def rock(x,y,z,s):
    o=D.objects.new('rock',Z.choice(RK)); C.scene.collection.objects.link(o); o.location=(x,y,z+s*.22); o.scale=(s*Z.uniform(.8,1.4),s,s*Z.uniform(.6,1)); o.rotation_euler=(0,0,Z.uniform(0,6)); return [o.name]
from trees import *
LIB={'c':[],'b':[],'y':[],'s':[]}; tr_=random.Random(77)
def lib(k,f,*a):
    b=set(D.objects.keys()); f(0,0,-900,1,*a); C.view_layer.update(); L_=[]
    for n in D.objects.keys():
        if n in b: continue
        o=D.objects[n]; o.data.transform(M.Translation((0,0,900))); L_.append(o.data); D.objects.remove(o)
    LIB[k].append(L_)
for sd,ta,pa in((3,1,0),(9,1.18,1),(12,.92,2),(17,1.08,0)): lib('c',conifer2,sd,ta,pa)
for sd,kd in((11,'oak'),(14,'oak'),(29,'oak'),(21,'beech'),(24,'beech')): lib('b',broad3,sd,kd)
lib('y',broad3,33,'young'); lib('s',bush2,2); lib('s',bush2,7)
last={}
def plant(k,x,y,z,s):
    if not rclear(x,y) or NOPL(x,y): return
    if HARD and any((kind(x+a,y+b) or 'P') in 'WRQ' for a,b in((0,0),(1.6,0),(-1.6,0),(0,1.6),(0,-1.6))): return
    n=len(LIB[k]); q=tr_.randrange(n); q=(q+1)%n if last.get(k)==q else q; last[k]=q; a=tr_.uniform(-.5,.5) if k!='c' else tr_.uniform(0,6.28); f=tr_.uniform(.93,1.08)
    for me in LIB[k][q]: o=D.objects.new('plant',me); C.scene.collection.objects.link(o); NEW.append(o.name); o.location=(x,y,z); o.rotation_euler=(0,0,a); o.scale=(s*f,s*f,s*tr_.uniform(.95,1.08))
def conifer(x,y,z,s): plant('c',x,y,z,s*1.06)
def broad(x,y,z,s): plant('b',x,y,z,s*1.12)
def young(x,y,z,s): plant('y',x,y,z,s)
def shrub(x,y,z,s): plant('s',x,y,z,s)

# ---- 岩山の峰（とがった岩の柱を束ねる）----
CR=[]
for sd in range(6):
    rr=random.Random(sd*7+3); vs=[];fs=[]; g=44; pk=[(0,0,1.0,1.0)]+[(math.cos(a)*d,math.sin(a)*d,rr.uniform(.45,.8),rr.uniform(.45,.65)) for a,d in((q*1.26+rr.uniform(-.4,.4),rr.uniform(.45,.75)) for q in range(5))]
    for a in range(g+1):
        for b_ in range(g+1):
            u=a/g*2.6-1.3; v=b_/g*2.6-1.3; h=0; wu=u+.13*noise.noise((u*3,v*3,sd)); wv_=v+.13*noise.noise((u*3+9,v*3,sd))
            for px,py,ph,pr in pk:
                d=max(abs(wu-px)*.92+abs(wv_-py)*.42,abs(wv_-py)*.95+abs(wu-px)*.35)/pr; h=max(h,ph*max(0,1-d)**.72)
            rg=1-abs(noise.noise((u*2.3,v*2.3,sd+3))*2.2); h*=.74+.36*rg; q_=.11; st=math.floor(h/q_)*q_; f_=(h-st)/q_; h=h*.45+(st+q_*max(0,min(1,(f_-.25)/.45)))*.55; h+=.022*noise.noise((u*8,v*8,sd))*(h>.02); vs.append((u,v,h-.03))
    for a in range(g):
        for b_ in range(g):
            q=a*(g+1)+b_; F_=(q,q+g+1,q+g+2,q+1)
            if max(vs[e][2] for e in F_)>.012: fs.append(F_)
    vs=[(p[0],p[1],p[2] if p[2]>.012 else -.12) for p in vs]
    o=mesh('crag',vs,fs,CRAG); CR.append(o.data); D.objects.remove(o)
def crag(x,y,z,w,h):
    z0=z-.1; lo=min(Hf(x+math.cos(a*.785)*w*k,y+math.sin(a*.785)*w*k) for a in range(8) for k in(.55,.95)); zb=min(z0,lo-.45); h=h+(z0-zb)*.9
    o=D.objects.new('plant',Z.choice(CR)); C.scene.collection.objects.link(o); o.location=(x,y,zb); o.scale=(w,w,h); o.rotation_euler=(0,0,Z.uniform(0,6.28)); return [o.name]
NEW=[]
def track(f,*a): NEW.clear(); f(*a); return list(NEW)
def loc(i,j,u,v): x,y=wpos(i,j); return x+(u-v)*S*R2,y+(u+v)*S*R2      # マスの中：u=東 v=北（-0.5〜0.5）
for (i,j),t in list(ty.items()):
    h=hs[i,j]; ins=inside((i,j)); x0,y0=wpos(i,j)
    if t=='F':
        # まん中を空けて、まわりに木を立てる（ロボが森に入れる）
        sp_=[(.36,.36,1.12),(-.10,.40,1.0),(.40,-.10,1.0),(-.38,.28,.9),(.28,-.38,.9),(-.36,-.12,.66),(-.10,-.38,.66)]; ks=[0]+Z.sample([1,2,3,4],3)+([Z.choice([5,6])] if Z.random()<.45 else [])
        for q in ks:
            u,v,s=sp_[q]; x,y=loc(i,j,u*1.12+Z.uniform(-.17,.17),v*1.12+Z.uniform(-.17,.17)); s*=Z.uniform(.72,1.18)*(.50 if NY-1-j>=16 else .60 if NY-1-j>=5 else .72); f=conifer if noise.noise((i*.45,j*.45,3))+Z.uniform(-.35,.35)>0 else broad
            n_=track(f,x,y,Hf(x,y)-.06*s,s*(1 if f is conifer else .92)); ins and rec('tree',y,n_)
        for q in range(Z.choice([1,2,3])):
            a=Z.uniform(0,6.28); d_=Z.uniform(.30,.62); x,y=loc(i,j,math.cos(a)*d_,math.sin(a)*d_); n_=track(shrub,x,y,Hf(x,y)-.04,Z.uniform(.7,1.2)); ins and rec('tree',y,n_)
    if t=='M':
        big_=1.0
        for u,v,w,q in [(.34,.34,2.6,6.6),(-.22,.36,2.2,4.8),(.36,-.22,2.2,4.8)]+([(-.38,-.02,1.2,1.9)] if Z.random()<.6 else [])+([(-.02,-.38,1.2,1.7)] if Z.random()<.6 else []):
            if not ins:
                if u!=.34 or (i+j)%2: continue
                f_=.62+1.15*max(0,.42+nz_(i,j,.21,55)); w*=2.5*(.8+.3*f_); q*=1.9*f_*cragk(i,NY-1-j)
            sp=.17 if ins else .55; x,y=loc(i,j,u+Z.uniform(-sp,sp),v+Z.uniform(-sp,sp)); n_=crag(x,y,Hf(x,y)-.45,w*(1.28 if ins and EP in '26' else 1)*Z.uniform(.9,1.12),(.88 if ins and EP in '26' else 1)*q*big_*(cragk(i,NY-1-j) if ins else 1)*Z.uniform(.75,1.2)); ins and rec('rock',y,n_)
        if not ins and any(ty.get((i+a,j+b))in('F','P') for a,b in((1,0),(-1,0),(0,1),(0,-1))):
            for q in range(4): x,y=loc(i,j,Z.uniform(-.5,.3),Z.uniform(-.5,.3)); (conifer if Z.random()<.7 else broad)(x,y,Hf(x,y)-.05,Z.uniform(.45,.75))
        if ins and Z.random()<.6 or Z.random()<.4: x,y=loc(i,j,Z.uniform(-.3,.4),Z.choice([.42,.40])); n_=track(conifer,x,y,Hf(x,y)-.05,Z.uniform(.42,.6)); ins and rec('tree',y,n_)
    if t in 'PV' and not CLEAR(i,NY-1-j):
        for q in range(Z.choice([0,0,1,1,2])):
            x,y=loc(i,j,Z.uniform(-.42,.42),Z.uniform(-.42,.42))
            if road(x,y)[0]>.05 or math.hypot(x-x0,y-y0)<1.7: continue
            s=Z.uniform(.14,.42); n_=rock(x,y,Hf(x,y)-.06*s,s) if Z.random()<.6 else track(shrub,x,y,Hf(x,y)-.04,Z.uniform(.4,.8)); ins and field(x,y)>.05 and rec('rock',y,n_)
build(); light()
if not HARD:      # 川底・湖の底の石
    zb=random.Random(5); keep=Z.getstate()
    for (i,j),t in list(ty.items()):
        if t not in 'WR' : continue
        for _ in range(8):
            x,y=loc(i,j,zb.uniform(-.5,.5),zb.uniform(-.5,.5)); h=Hf(x,y)
            if h<WL-.15: rock(x,y,h-.05,min(zb.uniform(.16,.34)*(1+1.6*(zb.random()<.22)),(WL-h)*.8))
    Z.setstate(keep)
zf=random.Random(77)
import os
FLO_=[]
def flowers():
    MF=[nmat('fl%d'%i,c,c2,3)[0] for i,(c,c2) in enumerate([((.80,.78,.70),(.95,.93,.86)),((.80,.55,.05),(.95,.74,.12)),((.36,.22,.62),(.55,.38,.80)),((.62,.10,.08),(.80,.20,.12))])]; B=[([],[]) for _ in MF]; T_=([],[]); cs_=[c for c,t in ty.items() if t in 'PC' and -9<=c[0]<=NX+9 and -9<=c[1]<=NY+9]
    for _ in range(int(len(cs_)*.34)):
        i,j=zf.choice(cs_); x0,y0=loc(i,j,zf.uniform(-.5,.5),zf.uniform(-.5,.5)); m=zf.choices(range(4),(5,5,2.4,1.2))[0]; R_=zf.uniform(.5,1.9)
        for _ in range(zf.randint(10,34)):
            x,y=x0+zf.gauss(0,R_),y0+zf.gauss(0,R_*.8); h=height(x,y)
            if h is None or road(x,y)[0]>.10 or field(x,y)<.12 or (not HARD and wet_(x,y)>.02) or (kind(x,y) or 'M') not in 'PCF': continue
            l=zf.uniform(.12,.24); w=zf.uniform(.045,.085); V_,F_=B[m]; k=len(V_); V_+=[(x-w,y-w*.6,h+l),(x+w,y-w*.6,h+l),(x+w,y+w*.6,h+l+w*1.3),(x-w,y+w*.6,h+l+w*1.3)]; F_.append((k,k+1,k+2,k+3))
    for (V_,F_),m in zip(B,MF):
        if F_ and os.environ.get('FLM'): FLO_.append(mesh('flower',V_,F_,m).name)      # 花は使わない（戦場らしさがなくなるため）。FLM=1 のときだけ、消す場所を調べるために置く
    for _ in range(int(len(cs_)*1.2)):      # 草むら
        i,j=zf.choice(cs_); x0,y0=loc(i,j,zf.uniform(-.5,.5),zf.uniform(-.5,.5)); h=height(x0,y0)
        if h is None or road(x0,y0)[0]>.12 or field(x0,y0)<.1: continue
        for _ in range(zf.randint(9,18)): a=zf.uniform(0,6.28); x,y=x0+zf.gauss(0,.14),y0+zf.gauss(0,.12); l=zf.uniform(.28,.62); k=len(T_[0]); T_[0].extend([(x-.03,y,h-.02),(x+.03,y,h-.02),(x+math.cos(a)*l*.4,y+math.sin(a)*l*.3,h+l)]); T_[1].append((k,k+1,k+2))
    mesh('blades',*T_,BL[0])
def stooks():
    p=Pk()
    for a in range(9): q=a*.698; p.box('hy',(math.cos(q)*.30,math.sin(q)*.30,.52),(.20,.20,1.15),M.Rotation(q,3,'Z')@M.Rotation(-.34,3,'Y'),zf.uniform(.3,.7))
    p.box('hy',(0,0,.80),(.42,.42,.12),None,.2); [p.box('hy',(math.cos(q)*.16,math.sin(q)*.16,1.18),(.20,.20,.30),M.Rotation(q,3,'Z')@M.Rotation(.45,3,'Y'),.8) for q in(0,1.05,2.1,3.14,4.2,5.24)]
    for x0,x1,y0,y1 in FLD:
        n=0
        for _ in range(60):
            if n>=3+((x1-x0)>2): break
            a,g=zf.uniform(x0-.9,x1+.9),zf.uniform(y0-.9,y1+.9); x,y=wpos(a,NY-1-g); f=field(x,y)
            if not .10<f<.40 or road(x,y)[0]>.97 or road0_(x,y)[0]>.1 or height(x,y) is None: continue
            nm=p.put(x,y,Hf(x,y)-.03,zf.uniform(0,180),1.0) if 0 else inst(p,x,y,Hf(x,y)-.03,zf.uniform(0,180),1.05); n+=1
            if inside((round(a),round(NY-1-g))): rec('house',y,nm)
flowers(); stooks()
for q_,h_ in enumerate(APR_):
    if q_%3!=1 and h_ not in BURN_: x_,y_=wpos(h_[0],NY-1-h_[1]); CHIM.append([round(x_+.9,2),round(y_+.5,2),round(Hf(x_,y_)+4.9,2)])
import time; t0=time.time(); print('built',time.process_time(),len(D.objects),flush=True)
if len(sys.argv)>5 and sys.argv[5]=='flm':
    ms=[]
    for c_ in((0,0,0,1),(1,1,1,1)): m=D.materials.new('fm'); m.use_nodes=True; q=m.node_tree; q.nodes.clear(); o=q.nodes.new('ShaderNodeOutputMaterial'); e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=c_; q.links.new(e.outputs[0],o.inputs[0]); ms.append(m)
    for o in D.objects:
        if o.type=='MESH' and o.data.materials: o.data.materials[0]=ms[o.name in FLO_]
    s_=C.scene; s_.cycles.samples=4; s_.cycles.use_denoising=False; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0; s_.render.filepath=out; bpy.ops.render.render(write_still=True); print('done flm'); sys.exit()
if len(sys.argv)>5 and sys.argv[5]=='wm':
    def em_(n,wt): 
        m=D.materials.new(n); m.use_nodes=True; q=m.node_tree; q.nodes.clear(); o=q.nodes.new('ShaderNodeOutputMaterial'); e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(0,0,0,1); q.links.new(e.outputs[0],o.inputs[0])
        if wt: v=q.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; sp_=q.nodes.new('ShaderNodeSeparateColor'); cb=q.nodes.new('ShaderNodeCombineColor'); q.links.new(v.outputs[0],sp_.inputs[0]); q.links.new(sp_.outputs[2],cb.inputs[0]); q.links.new(sp_.outputs[0],cb.inputs[1]); q.links.new(sp_.outputs[1],cb.inputs[2]); q.links.new(cb.outputs[0],e.inputs[0])
        return m
    bk,wt=em_('bk',0),em_('wt',1)
    for o in list(D.objects):
        if o.type=='MESH' and o.data.materials: o.data.materials[0]=wt if o.name.startswith('water') else bk
    s_=C.scene; s_.cycles.samples=8; s_.cycles.use_denoising=False; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0; s_.render.film_transparent=True; s_.render.filepath=out; bpy.ops.render.render(write_still=True); print('done wm')
elif len(sys.argv)>5:
    import numpy as np
    im_=D.materials.new('id'); im_.use_nodes=True; n=im_.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); e=n.nodes.new('ShaderNodeEmission'); oi=n.nodes.new('ShaderNodeObjectInfo'); dv=n.nodes.new('ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=1000; n.links.new(oi.outputs['Object Index'],dv.inputs[0]); n.links.new(dv.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],o.inputs[0])
    for q,(k,y,ns,c) in enumerate(IDS,1):
        for n_ in ns: D.objects[n_].pass_index=q
    for o in list(D.objects):
        if o.type!='MESH': continue
        if o.name.startswith('blades'): o.hide_render=True; continue
        if o.data.materials[0] is not im_: o.data.materials[0]=im_
    s_=C.scene; s_.cycles.samples=1; s_.cycles.use_denoising=False; s_.cycles.pixel_filter_type='BOX'; s_.cycles.filter_width=.01; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0; s_.render.image_settings.file_format='OPEN_EXR'; s_.render.image_settings.color_depth='32'; s_.render.filepath=out; bpy.ops.render.render(write_still=True)
    im=D.images.load(out); a=np.empty(W*H*4,'f'); im.pixels.foreach_get(a); a=a.reshape(H,W,4)[::-1]; np.save(f'n{EP}_ids.npy',np.where(a[...,3]>.5,np.rint(a[...,0]*1000),0).astype('int16'))
    json.dump(dict(fl=FLT,hm=dict(n=4,w=NX*4+1,h=NY*4+1,v=[round(max(-.95,Hf(*wpos(a/4-.5,b/4-.5))),2) for b in range(NY*4+1) for a in range(NX*4+1)]),ids=[[k,round(y,2)] for k,y,_,_ in IDS],cells=[[i,j,round(max(-.95,ch[i,j]),2),ty[i,j]] for i in range(NX) for j in range(NY)],smoke=SMOKE,chim=CHIM),open(f'n{EP}_ids.json','w')); print('done ids',len(IDS))
else:
    if W>4000:      # 大きい絵は6つに分けて描く（メモリ不足を防ぐ）。まわりを24px重ねて、あとで切る
        import os; r_=C.scene.render; r_.use_border=True; r_.use_crop_to_border=True; r_.use_persistent_data=False
        for ty_ in range(2):
            for tx in range(3):
                x0,x1,y0,y1=max(0,tx*W//3-24),min(W,(tx+1)*W//3+24),max(0,ty_*H//2-24),min(H,(ty_+1)*H//2+24); f_=out[:-4]+f'_{tx}{ty_}.png'
                if os.path.exists(f_): continue
                r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; r_.filepath=f_; bpy.ops.render.render(write_still=True); print('tile',tx,ty_,time.time()-t0,flush=True)
        print('done'); sys.exit()
    import os
    if os.environ.get('CROP'): a_=[float(v) for v in os.environ['CROP'].split(',')]; r_=C.scene.render; r_.use_border=True; r_.use_crop_to_border=True; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=a_[0],a_[2],1-a_[3],1-a_[1]
    C.scene.render.filepath=out; bpy.ops.render.render(write_still=True); print('done',time.time()-t0,len(D.objects))
