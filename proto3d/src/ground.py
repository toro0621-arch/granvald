import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
import random
from mathutils import noise
W,H,smp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
reset(); MATS.clear(); UW=1800*17.5/640; cam=scene((W,H),max(UW,UW*H/W),22,smp,(0,0,-8.85)); rn=random.Random(7)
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
S=6.2; R2=math.sqrt(.5)
def wpos(i,j): return ((i-j)*S*R2,(i+j)*S*R2)     # 45度回したマス（i=右奥, j=左奥）
hs={}
for i in range(-14,15):
    for j in range(-14,15):
        x,y=wpos(i,j)
        if y>44 or y<-92 or abs(x)>31: continue
        core=abs(i+j)<=0 and abs(i-j)<=3 or abs(i+j)==1 and abs(i-j)<=2 or -3<=i+j<0 and abs(i-j)<=4
        h=0
        if not core: h=rn.choice([0,0,.0,.8]) if y>0 else rn.choice([0,0,-.7])
        if y>14: h=rn.choice([.8,1.6,2.4])
        if y>27: h=rn.choice([2.4,3.2,4.2])
        if y<-30: h=rn.choice([0,0,0,-.7,.8])
        if x>13 and 4<y<27: h=rn.choice([1.6,2.6,3.2])
        if x<-17: h=rn.choice([.8,1.6])
        hs[i,j]=h
        g=8; vs=[];fs=[]
        for a in range(g+1):
            for b_ in range(g+1):
                u=(a/g-.5)*S; v=(b_/g-.5)*S; px=x+(u-v)*R2; py=y+(u+v)*R2; e=(a in(0,g) or b_ in(0,g)); vs.append((px,py,h-(.07 if e and h!=0 else 0)))
        for a in range(g):
            for b_ in range(g): q=a*(g+1)+b_; fs.append((q,q+g+1,q+g+2,q+1))
        mesh('top',vs,fs,GRASS)
        cs=[(-1,-1),(1,-1),(1,1),(-1,1)]; vs=[];k=S/2-.02
        for z in(h-.12,h-1.0,h-9):
            for a,b_ in cs: vs.append((x+(a*k-b_*k)*R2,y+(a*k+b_*k)*R2,z))
        mesh('side',vs,[(l*4+q,l*4+(q+1)%4,l*4+4+(q+1)%4,l*4+4+q) for l in range(2) for q in range(4)],DIRT)
def height(x,y):
    a=(x/(S*R2)+y/(S*R2))/2; b_=(y/(S*R2)-x/(S*R2))/2; return hs.get((round(a),round(b_)))
# 草の葉
for bi,n in((0,115000),(1,70000)):
    vs=[];fs=[]
    for _ in range(n):
        x=rn.uniform(-27,27); y=rn.uniform(-88,36); h=height(x,y)
        if h is None: continue
        if noise.noise((x*.33,y*.33,1))>.12 and rn.random()<.8: continue
        L_=rn.uniform(.12,.34)*(1.5 if rn.random()<.06 else 1); a=rn.uniform(0,6.28); w=.045; dx,dy=math.cos(a)*w,math.sin(a)*w; k=len(vs)
        vs+=[(x-dx,y-dy,h),(x+dx,y+dy,h),(x+rn.uniform(-.12,.12),y+rn.uniform(-.12,.12),h+L_)]; fs.append((k,k+1,k+2))
    mesh('blades',vs,fs,BL[bi])
def rock(x,y,z,s):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1,location=(x,y,z+s*.25)); o=C.object; sd=rn.uniform(0,99)
    for v in o.data.vertices: q=v.co.copy(); v.co=q*(1+.55*noise.noise(q*1.1+V((sd,0,0)))+.18*noise.noise(q*3+V((sd,0,0)))); 
    o.scale=(s*rn.uniform(.8,1.4),s,s*rn.uniform(.6,1)); o.rotation_euler=(0,0,rn.uniform(0,6)); o.data.materials.append(ROCK)
def conifer(x,y,z,s):
    bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=.28*s,radius2=.1*s,depth=2*s,location=(x,y,z+s)); C.object.data.materials.append(BARK)
    vs=[];fs=[]
    for t in range(6):
        r=(1.75-t*.27)*s; z0=z+(1.1+t*.85)*s; n=15; k=len(vs); vs.append((x,y,z0+1.55*s))
        for q in range(n): a=q/n*6.283+t; rr=r*(1 if q%2 else .68)*rn.uniform(.88,1.1); vs.append((x+math.cos(a)*rr,y+math.sin(a)*rr,z0-(.28*s if q%2 else 0)))
        fs+=[(k,k+1+q,k+1+(q+1)%n) for q in range(n)]
    mesh('con',vs,fs,rn.choice(LEAF))
def broad(x,y,z,s):
    bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=.38*s,radius2=.22*s,depth=2.4*s,location=(x,y,z+1.2*s)); C.object.data.materials.append(BARK)
    for q in range(8):
        a=rn.uniform(0,6.28); d=rn.uniform(.3,1.25)*s if q else 0; bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=rn.uniform(.85,1.3)*s,location=(x+math.cos(a)*d,y+math.sin(a)*d,z+rn.uniform(2.6,4.4)*s)); o=C.object; sd=rn.uniform(0,99)
        for v in o.data.vertices: c=v.co.copy(); v.co=c*(1+.16*noise.noise(c*3.2/s+V((sd,0,0)))+.12*noise.noise(c*8/s))
        o.data.materials.append(LEAF2)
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
    for me in LIB[k][q]: o=D.objects.new('plant',me); C.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,a); o.scale=(s*f,s*f,s*tr_.uniform(.95,1.08))
def conifer(x,y,z,s): plant('c',x,y,z,s*1.06)
def broad(x,y,z,s): plant('b',x,y,z,s*1.12)
def young(x,y,z,s): plant('y',x,y,z,s)
def shrub(x,y,z,s): plant('s',x,y,z,s)
OBJ=[]
def wrap(f,kind):
    def g(x,y,z,s):
        b=set(D.objects.keys()); f(x,y,z,s); OBJ.append((kind,x,y,z,s,[k for k in D.objects.keys() if k not in b]))
    return g
conifer=wrap(conifer,'tree'); broad=wrap(broad,'tree'); rock=wrap(rock,'rock'); young=wrap(young,'shrub'); shrub=wrap(shrub,'shrub')
for (x,y,t,s) in [(-15.5,10,'c',1.15),(-13,15,'c',1.35),(-17,17,'c',1.5),(-9.5,18.5,'b',1.15),(-4,20,'c',1.2),(-1,22,'c',1.4),(4,19.5,'c',1.25),(7.3,21,'b',1.2),(11,17,'c',1.35),(14.5,14,'c',1.3),(13.2,9.5,'b',1.0),(17,10,'c',1.5),(16,4.5,'c',1.1),(-18,4,'b',1.05),(-7,22,'c',1.5),(18,19,'c',1.6),(-18,-14,'c',1.0),(17,-12,'b',.9)]:
    h=height(x,y); 
    if h is None: continue
    (conifer if t=='c' else broad)(x,y,h,s)
for (x,y,s) in [(12.6,5.5,1.2),(11.2,4.2,.55),(-12.5,6.4,.9),(-11.6,-6.5,.7),(-13,-7.6,1.2),(1.5,12.5,.8),(9,-13,.9),(-2,-13,.6),(3,-16,1.1),(13.5,-6,.5),(0.5,5.5,.22),(-8,-3.5,.25),(1.5,-6,.3),(10,1,.25)]:
    h=height(x,y); 
    if h is not None: rock(x,y,h,s)

r3=random.Random(21); n=0; put=[]
while n<62:
    x=r3.uniform(-27,27); y=r3.uniform(-84,40)
    if (abs(x)<15 and -34<y<13) or (abs(x)<19 and y<24 and y>-12) or (y<-34 and abs(x)<9) or any((x-a)**2+(y-b_)**2<14 for a,b_ in put): continue
    h=height(x,y); n+=1
    if h is None: continue
    put.append((x,y))
    if r3.random()<.2: rock(x,y,h,r3.uniform(.5,1.3))
    elif r3.random()<.72: conifer(x,y,h,r3.uniform(1,1.5))
    else: broad(x,y,h,r3.uniform(.9,1.2))

for (k_,x,y,z,s_,n_) in list(OBJ):     # 木の根元に、低い茂みと若木をそえる
    if k_!='tree': continue
    for q in range(tr_.choice([0,1,1,2])):
        a=tr_.uniform(0,6.28); d=tr_.uniform(1.0,1.7); xx,yy=x+math.cos(a)*d,y+math.sin(a)*d
        if height(xx,yy)==z: (shrub if tr_.random()<.9 else young)(xx,yy,z,tr_.uniform(.7,1.15))

if len(sys.argv)>5:   # 番号の絵：どの点がどの物か
    ids=[]; em={}
    def im_(i):
        m=D.materials.new('id%d'%i); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(i/1000,0,0,1); nt.links.new(e.outputs[0],o.inputs[0]); return m
    def setm(o,m):
        if not o.data.materials: o.data.materials.append(m)
        for sl in o.material_slots: sl.link='OBJECT'; sl.material=m
    zero=im_(0); who={}
    for q,(k,x,y,z,s_,ns) in enumerate(OBJ): ids.append(dict(k=k,x=x,y=y,s=s_)); m=im_(len(ids)); [who.__setitem__(n,m) for n in ns]
    tops=[o for o in D.objects if o.name.startswith('top')]; sides=[o for o in D.objects if o.name.startswith('side')]
    key=lambda o:0 if o.name in('top','side') else int(o.name.split('.')[1])
    tops.sort(key=key); sides.sort(key=key); cells=list(hs.items())
    for (c,h),t,sd in zip(cells,tops,sides):
        if h>0: ids.append(dict(k='block',c=c,x=wpos(*c)[0],y=wpos(*c)[1],h=h)); m=im_(len(ids)); who[t.name]=m; who[sd.name]=m
    for o in list(D.objects):
        if o.type!='MESH': continue
        if o.name.startswith('blades'): o.hide_render=True
        else: setm(o,who.get(o.name,zero))
    s_=C.scene; s_.cycles.samples=1; s_.cycles.use_denoising=False; s_.cycles.pixel_filter_type='BOX'; s_.cycles.filter_width=.01; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0
    s_.render.image_settings.file_format='OPEN_EXR'; s_.render.image_settings.color_depth='32'; s_.render.filepath=out; bpy.ops.render.render(write_still=True)
    im=D.images.load(out); import numpy as np
    a=np.empty(W*H*4,'f'); im.pixels.foreach_get(a); a=a.reshape(H,W,4)[::-1]; np.save('ids.npy',np.where(a[...,3]>.5,np.rint(a[...,0]*1000),0).astype('int16'))
    json.dump(dict(ids=ids,cells=[[c[0],c[1],h] for c,h in cells]),open('ids.json','w')); print('done ids',len(ids)); sys.exit()
import time; t0=time.time(); C.scene.render.filepath=out; bpy.ops.render.render(write_still=True); print('done',time.time()-t0)
