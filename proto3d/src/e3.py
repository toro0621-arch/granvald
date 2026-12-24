import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
import random
from mathutils import noise
W,H,smp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; GQ=.25 if smp<8 else 1.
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
MAP="""FFMMMFPPPPPPPPPFFFMMMMFF
FFFMMFPPPPPPPPPPFFFMMFFF
FFFFFPPPPPPPPPPPPFFFFFFP
PFFFPPPPFPPPPPPPPPFFFPPP
PPFPPPPFFPPPPPPPPPPPPPPP
PPPPPPPPPPPPPPPPPPPPPPPP
PPPPPPPPPPPPPPPPPFFPPPPP
FPPPPPPPPPPPPPPPFFFPPPPP
FFPPPPPPPPPPPPPPPFPPPPPP
FPPPPPHCCCCCCHPPPPPPPPPF
PPPPPCCCCHCCCCCPPPPPPPFF
PPPPHCCCCCCCCCCHPPPPPPPF
PPPPCCCCCCCCCCCCPPPPPPPP
PPPPPCHCCCCCCCHCPPPPPPPP
WPPPPPCCCHCCCCCPPPPPPPPP
WWPPPPCCCCCCHCPPPPPPPFFP
WWWPPHPPCCCCPPPPPPPPFFFF
WWWWPPPPPPPPPPPPPPPPPFFP
WWWWWPPPPPPPPPPPPPPPPPPP
WWWWWPPPPPPPPPPPPPPPPPPP
WWWWPPPFFPPPPPPPPPPPPPPP
WWWPPPFFFPPPPPPPPPPPPPFF
WWPPPPPFPPPPPPPPPPPPPFFF
PPPPPPPPPPPPPPPPPPPPPPFF
PFFPPPPPPPPPPPPPPPPPPPPP
FFFFPPPPPPPPPPPPFFPPPPPP
FFFPPPPPPPPPPPPPPFFPPPPP
FFPPPPPPPPPPPPPPPPPPPPPP""".split()
assert len(MAP)==NY and all(len(l)==NX for l in MAP),[len(l) for l in MAP]
S=6.2; R2=math.sqrt(.5); K=S*R2; Z=random.Random(598)
def wpos(i,j): return ((i-j)+1)*K,(i+j-16)*K           # i=東, j=11-南。北が左上、東が右上
def cellof(x,y): a=x/K-1; b=y/K+16; return (a+b)/2,(b-a)/2
nz_=lambda x,y,f,sd: noise.noise((x*f,y*f,sd))
WHEAT_OUT=[(27,29,8,11),(31,33,9,10),(28,31,22,24),(14,17,31,33),(4,6,31,32),(-8,-6,26,29),(-7,-5,7,9),(33,36,3,5),(22,25,33,34),(27,28,33,36),(39,42,15,17),(38,40,25,28),(24,26,-6,-4),(8,10,36,38)]
def typ(i,j):
    x,y=i,NY-1-j
    if 0<=x<NX and 0<=y<NY: return MAP[y][x]
    if x<0 and abs(y-18+.5*nz_(x,y,.4,3))<4.2+min(4,-x*.55)-max(0,-x-9)*.8: return 'W'      # 湖は西へ続く
    if abs(x-11)<1.2 or (x>=NX and abs(y-19)<1.2): return 'P'                                  # 街道のわき
    far_=wpos(i,j)[1]-213-22*nz_(x,y,.09,31)      # いちばん奥は、森のふもとと山なみ
    if far_>0: return 'M'
    if far_>-17 and nz_(x,y,.35,6)>-.42: return 'F'
    d=-y                                                                                      # 北へどれだけ離れたか
    if d>0:
        m=d-9+5*nz_(x,y,.13,9)+max(0,(abs(x-11)-9)*.16)
        if m>0: return 'M'
        if m>-3.2 and nz_(x,y,.3,4)>-.25: return 'F'
    for a,b,c,e in WHEAT_OUT:
        if a<=x<=b and c<=y<=e: return 'P'
    n=nz_(x,y,.17,21)+.35*nz_(x,y,.5,8)
    return 'F' if n>.13 else 'P'
def hbase(i,j):
    y=NY-1-j; x=i; r=random.Random(i*131+j*17).random(); t=typ(i,j)
    if t=='W': return -.95
    wv_=1.6*nz_(x,y,.22,41); h=sum(.9 for q_ in (4.2,.3,-4.5,-9) if y+wv_<q_)
    for hx,hy,hr,hp in((19.5,14,4.2,1.2),(5.5,25,3.4,1.0),(31,16,5,1.4),(-6,12,4,1.2),(33,0,6,1.3)):
        h=max(h,hp*max(0,1-math.hypot(x-hx,y-hy)/hr)*1.5 if hr else 0)
    h=round(h/.9)*.9
    if t=='F' and r<.18: h+=.45
    if t=='M': h+=1.6+(.5 if r<.4 else 0)
    return round(h,2)
hs={}; ty={}
for i in range(-60,90):
    for j in range(-60,90):
        x,y=wpos(i,j)
        if abs(x-CX)>140 or y>296 or y<-150: continue
        hs[i,j]=hbase(i,j); ty[i,j]=typ(i,j)
inside=lambda c:0<=c[0]<NX and 0<=c[1]<NY
def height(x,y): a,b=cellof(x,y); return hs.get((round(a),round(b)))
def kind(x,y): a,b=cellof(x,y); return ty.get((round(a),round(b)))
def road(x,y):     # 街道と村の道：0〜1（2つめは石畳）
    a,b=cellof(x,y); gy=NY-1-b; town=8.6<gy<15.6; wob=.55*math.sin(gy*.42)*(gy>16)*min(1,(gy-16)/3)+.5*math.sin(gy*.5+1)*(gy<8)*min(1,(8-gy)/3); d=abs(a-11-wob); m=1-max(0,min(1,(d-.17)/.12))
    v=1 if town else 0
    for (x0,x1,yy) in ((3.7,16.3,12.0),(5.7,11.2,15.0),(10.9,14.4,10.0)):
        if x0<=a<=x1 and abs(gy-yy)<.3: m=max(m,1-max(0,min(1,(abs(gy-yy)-.11)/.09))); v=1
    if a>11.2: ye=19+.5*math.sin((a-11)*.38)*min(1,(a-11)/4); m=max(m,1-max(0,min(1,(abs(gy-ye)-.16)/.11)))
    if 16<a<24 and abs(gy-12-.0)<.3 and a<17.5: v=1
    if gy<-.5 and hs.get((round(a),round(b)),0)>4: m=0
    return max(0,min(1,m+.55*noise.noise((x*.9,y*.9,5))*(m>0)*(m<1))),v*m
# 草地の材質に、道と石畳を足す
nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; old=bs.inputs['Base Color'].links[0].from_socket
at=N.new('ShaderNodeVertexColor'); at.layer_name='c'; sp=N.new('ShaderNodeSeparateColor'); L.new(at.outputs[0],sp.inputs[0]); ps=N.new('ShaderNodeNewGeometry')
n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=2.2; n1.inputs['Detail'].default_value=8; L.new(ps.outputs['Position'],n1.inputs['Vector']); c1=N.new('ShaderNodeValToRGB'); c1.color_ramp.elements[0].position=.3; c1.color_ramp.elements[1].position=.7; c1.color_ramp.elements[0].color=(.17,.105,.055,1); c1.color_ramp.elements[1].color=(.40,.28,.16,1); L.new(n1.outputs[0],c1.inputs[0])
vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=2.1; L.new(ps.outputs['Position'],vo.inputs['Vector']); vc=N.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value=2.1; L.new(ps.outputs['Position'],vc.inputs['Vector']); hs_=N.new('ShaderNodeSeparateColor'); L.new(vc.outputs['Color'],hs_.inputs[0])
cr2=N.new('ShaderNodeValToRGB'); cr2.color_ramp.elements[0].color=(.15,.145,.14,1); cr2.color_ramp.elements[1].color=(.38,.37,.35,1); L.new(hs_.outputs[0],cr2.inputs[0]); ed=N.new('ShaderNodeMapRange'); ed.inputs[1].default_value=.02; ed.inputs[2].default_value=.09; L.new(vo.outputs['Distance'],ed.inputs[0])
def mixn(f,a,b): m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(f,m.inputs[0]); (L.new(a,m.inputs[6]) if hasattr(a,'links') else setattr(m.inputs[6],'default_value',a)); L.new(b,m.inputs[7]); return m.outputs[2]
cob=mixn(ed.outputs[0],(.07,.055,.04,1),cr2.outputs[0]); a1=mixn(sp.outputs[0],old,c1.outputs[0]); a2=mixn(sp.outputs[1],a1,cob); L.new(a2,bs.inputs['Base Color'])
hm=N.new('ShaderNodeMath'); hm.operation='MULTIPLY'; L.new(ed.outputs[0],hm.inputs[0]); L.new(sp.outputs[1],hm.inputs[1]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.8; bp.inputs['Distance'].default_value=.12; L.new(hm.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],bs.inputs['Normal'])
# 岩山：段々の割れ目と、上を向いた面の苔
CRAG,nt,b,cr,tc,nz=nmat('crag',(.075,.070,.072),(.37,.35,.32),.42); N=nt.nodes; L=nt.links; nz.inputs['Roughness'].default_value=.75
wv=N.new('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value=1.5; wv.inputs['Detail'].default_value=7; L.new(tc.outputs['Position'],wv.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=.4; L.new(wv.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Normal'],sx.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.72; mr.inputs[2].default_value=.93; L.new(sx.outputs[2],mr.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(mr.outputs[0],mu.inputs[0]); L.new(nz.outputs[0],mu.inputs[1]); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=1.35; mm.use_clamp=True; L.new(mu.outputs[0],mm.inputs[0]); m=N.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(mm.outputs[0],m.inputs[0]); L.new(cr.outputs[0],m.inputs[6]); m.inputs[7].default_value=(.075,.125,.03,1); L.new(m.outputs[2],b.inputs['Base Color'])
WATER,nt,b,cr,tc,nz=nmat('water',(.008,.055,.11),(.02,.115,.17),.12,rough=.09); b.inputs['Specular IOR Level'].default_value=.6; w1=nt.nodes.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=1.5; w1.inputs['Detail'].default_value=4; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.6,1.9,1); nt.links.new(tc.outputs['Position'],mp.inputs[0]); nt.links.new(mp.outputs[0],w1.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.2; nt.links.new(w1.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
IDS=[]      # (種類, 奥行き y, 物の名前, マス)
def rec(k,y,names,c=None): IDS.append((k,y,names,c))
# ---- 地面 ----
for (i,j),h in hs.items():
    x,y=wpos(i,j); t=ty[i,j]; g=20 if inside((i,j)) or (t in 'PCH' and (abs(i-11)<4 or abs(NY-1-j-19)<3)) else 6; vs=[];fs=[];cs=[]
    for a in range(g+1):
        for b_ in range(g+1):
            u=(a/g-.5)*S; v=(b_/g-.5)*S; px=x+(u-v)*R2; py=y+(u+v)*R2; e=a in(0,g) or b_ in(0,g); dz=0
            if t=='M': dz=.35*noise.noise((px*.7,py*.7,2))-(.12 if e else 0)
            elif t!='W': dz=-(.07 if e else 0)+(.05*noise.noise((px*.5,py*.5,7)) if not e else 0)
            r_,c_=road(px,py) if t in 'PCH' else (0,0); vs.append((px,py,h+dz-.05*r_*(not e))); cs.append((r_,c_,0,1))
    for a in range(g):
        for b_ in range(g): q=a*(g+1)+b_; fs.append((q,q+g+1,q+g+2,q+1))
    o=mesh('top',vs,fs,{'M':CRAG,'W':WATER}.get(t,GRASS)); at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c]); nm=[o.name]
    if t!='W':
        vs=[];fs=[]; n=12; k=S/2-.02; ring=[]
        for sd in range(4):
            for q in range(n): f=q/n*2-1; ring.append([(f,-1),(1,f),(-f,1),(-1,-f)][sd])
        lv=[-.1,-.5,-1.1,-2.0,-9]
        for z in lv:
            for a,b_ in ring: ww=k*(1-(.05*max(0,noise.noise((a*3+i*5,b_*3+j*5,z*2))) if z<-.2 else 0)); px=x+(a-b_)*ww*R2; py=y+(a+b_)*ww*R2; vs.append((px,py,h+z))
        m_=len(ring)
        for l in range(len(lv)-1):
            for q in range(m_): fs.append((l*m_+q,l*m_+(q+1)%m_,(l+1)*m_+(q+1)%m_,(l+1)*m_+q))
        nm.append(mesh('side',vs,fs,CRAG if t=='M' else DIRT).name)
    if inside((i,j)) and h>0: rec('block',y,nm,(i,j))
# ---- 草の葉 ----
for bi,n in((0,int(620000*GQ)),(1,int(360000*GQ))):
    vs=[];fs=[]
    for _ in range(n):
        x=Z.uniform(CX-136,CX+136); y=Z.uniform(-140,215); h=height(x,y); t=kind(x,y)
        if h is None or t in 'WM' or road(x,y)[0]>.25: continue
        if noise.noise((x*.33,y*.33,1))>.12 and Z.random()<.8: continue
        L_=Z.uniform(.12,.34)*(1.5 if Z.random()<.06 else 1); a=Z.uniform(0,6.28); w=.045; dx,dy=math.cos(a)*w,math.sin(a)*w; k=len(vs); vs+=[(x-dx,y-dy,h),(x+dx,y+dy,h),(x+Z.uniform(-.12,.12),y+Z.uniform(-.12,.12),h+L_)]; fs.append((k,k+1,k+2))
    mesh('blades',vs,fs,BL[bi])
RK=[]      # 石は12種類を先に作って使い回す（1つずつ作ると物が増えるほど遅くなる）
for q_ in range(12):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1); o=C.object; sd=Z.uniform(0,99)
    for v in o.data.vertices: q=v.co.copy(); v.co=q*(1+.55*noise.noise(q*1.1+V((sd,0,0)))+.18*noise.noise(q*3+V((sd,0,0)))+.07*noise.noise(q*7))
    o.data.materials.append(CRAG); RK.append(o.data); D.objects.remove(o)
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
    o=D.objects.new('plant',Z.choice(CR)); C.scene.collection.objects.link(o); o.location=(x,y,z-.1); o.scale=(w,w,h); o.rotation_euler=(0,0,Z.uniform(0,6.28)); return [o.name]
NEW=[]
def track(f,*a): NEW.clear(); f(*a); return list(NEW)
def loc(i,j,u,v): x,y=wpos(i,j); return x+(u-v)*S*R2,y+(u+v)*S*R2      # マスの中：u=東 v=北（-0.5〜0.5）
for (i,j),t in list(ty.items()):
    h=hs[i,j]; ins=inside((i,j)); x0,y0=wpos(i,j)
    if t=='F':
        # まん中を空けて、まわりに木を立てる（ロボが森に入れる）
        sp_=[(.36,.36,1.12),(-.10,.40,1.0),(.40,-.10,1.0),(-.38,.28,.9),(.28,-.38,.9),(-.36,-.12,.66),(-.10,-.38,.66)]; ks=[0]+Z.sample([1,2,3,4],3)+([Z.choice([5,6])] if Z.random()<.45 else [])
        for q in ks:
            u,v,s=sp_[q]; x,y=loc(i,j,u+Z.uniform(-.06,.06),v+Z.uniform(-.06,.06)); s*=Z.uniform(.86,1.1)*(.50 if NY-1-j>=16 else .60 if NY-1-j>=5 else .72); f=conifer if noise.noise((i*.45,j*.45,3))+Z.uniform(-.35,.35)>0 else broad
            n_=track(f,x,y,h,s*(1 if f is conifer else .92)); ins and rec('tree',y,n_)
        for q in range(Z.choice([1,2,3])):
            a=Z.uniform(0,6.28); x,y=loc(i,j,math.cos(a)*.42,math.sin(a)*.42); n_=track(shrub,x,y,h,Z.uniform(.7,1.2)); ins and rec('tree',y,n_)
    if t=='M':
        far=True; big=1.0 if far else .5
        for u,v,w,q in [(.34,.34,2.6,6.6),(-.22,.36,2.2,4.8),(.36,-.22,2.2,4.8)]+([(-.38,-.02,1.2,1.9)] if Z.random()<.6 else [])+([(-.02,-.38,1.2,1.7)] if Z.random()<.6 else []):
            if not ins:
                if u!=.34 or (i+j)%2: continue
                f_=.62+1.15*max(0,.42+nz_(i,j,.21,55)); w*=2.5*(.8+.3*f_); q*=1.9*f_
            sp=.05 if ins else .55; x,y=loc(i,j,u+Z.uniform(-sp,sp),v+Z.uniform(-sp,sp)); n_=crag(x,y,h,w*Z.uniform(.9,1.12),q*big*Z.uniform(.75,1.2)); ins and rec('rock',y,n_)
        if not ins and any(ty.get((i+a,j+b))in('F','P') for a,b in((1,0),(-1,0),(0,1),(0,-1))):
            for q in range(4): x,y=loc(i,j,Z.uniform(-.5,.3),Z.uniform(-.5,.3)); (conifer if Z.random()<.7 else broad)(x,y,h,Z.uniform(.45,.75))
        if Z.random()<.5: x,y=loc(i,j,Z.uniform(-.3,.4),Z.choice([.42,.40])); n_=track(conifer,x,y,h,Z.uniform(.42,.6)); ins and rec('tree',y,n_)
    if t=='P' and i!=11:
        for q in range(Z.choice([0,0,1,1,2])):
            x,y=loc(i,j,Z.uniform(-.42,.42),Z.uniform(-.42,.42))
            if road(x,y)[0]>.05 or math.hypot(x-x0,y-y0)<1.7: continue
            s=Z.uniform(.14,.42); n_=rock(x,y,h,s) if Z.random()<.6 else track(shrub,x,y,h,Z.uniform(.4,.8)); ins and rec('rock',y,n_)
exec(open('/home/claude/proto/village3.py').read())
import time; t0=time.time(); print('built',time.process_time(),len(D.objects),flush=True)
if len(sys.argv)>5:
    import numpy as np
    im_=D.materials.new('id'); im_.use_nodes=True; n=im_.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); e=n.nodes.new('ShaderNodeEmission'); oi=n.nodes.new('ShaderNodeObjectInfo'); dv=n.nodes.new('ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=1000; n.links.new(oi.outputs['Object Index'],dv.inputs[0]); n.links.new(dv.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],o.inputs[0])
    for q,(k,y,ns,c) in enumerate(IDS,1):
        for n_ in ns: D.objects[n_].pass_index=q
    for o in list(D.objects):
        if o.type!='MESH': continue
        if o.name.startswith('blades'): o.hide_render=True; continue
        if o.data.materials[0] is not im_: o.data.materials[0]=im_
    s_=C.scene; s_.cycles.samples=1; s_.cycles.use_denoising=False; s_.cycles.pixel_filter_type='BOX'; s_.cycles.filter_width=.01; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0; s_.render.image_settings.file_format='OPEN_EXR'; s_.render.image_settings.color_depth='32'; s_.render.filepath=out; bpy.ops.render.render(write_still=True)
    im=D.images.load(out); a=np.empty(W*H*4,'f'); im.pixels.foreach_get(a); a=a.reshape(H,W,4)[::-1]; np.save('e3_ids.npy',np.where(a[...,3]>.5,np.rint(a[...,0]*1000),0).astype('int16'))
    json.dump(dict(ids=[[k,round(y,2)] for k,y,_,_ in IDS],cells=[[i,j,hs[i,j],ty[i,j]] for i in range(NX) for j in range(NY)],smoke=SMOKE),open('e3_ids.json','w')); print('done ids',len(IDS))
else:
    if W>4000:      # 大きい絵は6つに分けて描く（メモリ不足を防ぐ）。まわりを24px重ねて、あとで切る
        import os; r_=C.scene.render; r_.use_border=True; r_.use_crop_to_border=True; r_.use_persistent_data=False
        for ty_ in range(2):
            for tx in range(3):
                x0,x1,y0,y1=max(0,tx*W//3-24),min(W,(tx+1)*W//3+24),max(0,ty_*H//2-24),min(H,(ty_+1)*H//2+24); f_=out[:-4]+f'_{tx}{ty_}.png'
                if os.path.exists(f_): continue
                r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; r_.filepath=f_; bpy.ops.render.render(write_still=True); print('tile',tx,ty_,time.time()-t0,flush=True)
        print('done'); sys.exit()
    C.scene.render.filepath=out; bpy.ops.render.render(write_still=True); print('done',time.time()-t0,len(D.objects))
