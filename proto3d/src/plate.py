import sys; sys.path.insert(0,'/home/claude/proto')
from mech import *
import random
from mathutils import noise
W,H,smp,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
reset(); MATS.clear(); cam=scene((W,H),25,22,smp,(0,0,4.0)); rn=random.Random(7)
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

from trees import *
g=40; mesh('top',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[(0,1,2,3)],GRASS)
for bi in(0,1):
    vs=[];fs=[]
    for _ in range(26000):
        x=rn.uniform(-14,14); y=rn.uniform(-9,12)
        if noise.noise((x*.33,y*.33,1))>.12 and rn.random()<.8: continue
        L_=rn.uniform(.12,.34); a=rn.uniform(0,6.28); w=.045; dx,dy=math.cos(a)*w,math.sin(a)*w; q=len(vs); vs+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+rn.uniform(-.12,.12),y+rn.uniform(-.12,.12),L_)]; fs.append((q,q+1,q+2))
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


cam.data.type='PERSP'; cam.data.lens=62; cam.location=V((0,-13,3.0)); cam.rotation_euler=(V((0,0,5.0))-cam.location).to_track_quat('-Z','Y').to_euler()
q=random.Random(5)
for y0 in(9,15,22,30):
    for k in range(13):
        x=(k-6)*(3.6+y0*.12)+q.uniform(-1.2,1.2); y=y0+q.uniform(-2,2)
        if y0<12 and abs(x)<7: continue
        (conifer2(x,y,0,q.uniform(1.0,1.7),q.randrange(99),q.uniform(.95,1.2),q.randrange(3)) if q.random()<.62 else broad3(x,y,0,q.uniform(1.2,1.7),q.randrange(99),'oak' if q.random()<.6 else 'beech'))
import time; t0=time.time(); C.scene.render.filepath=out; bpy.ops.render.render(write_still=True); print('done',time.time()-t0)
