"""いろいろな機体で使う部品：布、旗、印、鎖、丸い肩"""
from cal_hd import *
import mech,random
def cloth_mat(name,cols,scale=1.6,rough=.9):
    """布。cols が2色以上なら迷彩"""
    if name in MATS: return MATS[name]
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=3; n.inputs['Roughness'].default_value=.55; L.new(tc.outputs['Object'],n.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    if len(cols)==1: cols=[tuple(q*.62 for q in cols[0]),cols[0]]; r.color_ramp.interpolation='LINEAR'; P_=[.35,.65]
    else: r.color_ramp.interpolation='CONSTANT'; P_=[0]+[.40+.10*i for i in range(len(cols)-1)]
    for i,(p,c) in enumerate(zip(P_,cols)):
        q=e[i] if i<2 else e.new(p); q.position=p; q.color=(*c,1)
    L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.15
    w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=38; L.new(tc.outputs['Object'],w.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.02; L.new(w.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); MATS[name]=m; return m
def flat(name,col): return mat(name,col,.6,0,edge=.05,grime=.05)
def sheet(s,k,m,f,nu,nv,thick=.03,line=.022,cut=None):
    """f(u,v)→点 の布。cut(u) は、すそのやぶれ（0〜1でどこまで残すか）"""
    vs=[];fs=[]
    for j in range(nv+1):
        for i in range(nu+1): u=i/nu; v=j/nv*(cut(u) if cut else 1); vs.append(f(u,v))
    for j in range(nv):
        for i in range(nu): a=j*(nu+1)+i; fs.append((a,a+1,a+nu+2,a+nu+1))
    me=D.meshes.new(k); me.from_pydata([V(p) for p in vs],[],fs); ob=D.objects.new(k,me); C.scene.collection.objects.link(ob); ob.parent=s.bone(k); me.materials.append(m); [setattr(p,'use_smooth',True) for p in me.polygons]
    so=ob.modifiers.new('t','SOLIDIFY'); so.thickness=thick; so.offset=0
    if line: me.materials.append(outline_mat()); o2=ob.modifiers.new('o','SOLIDIFY'); o2.thickness=line; o2.offset=1; o2.use_flip_normals=True; o2.use_rim=False; o2.material_offset=1
    s.parts.append(ob); return ob
def ragged(seed,base=.80,amp=.20,n=9):
    rn=random.Random(seed); p=[base+rn.uniform(-amp,amp) for _ in range(n+1)]; return lambda u:(lambda i,t: p[i]*(1-t)+p[min(n,i+1)]*t)(min(n-1,int(u*n)),(u*n)%1 if u<1 else 1)
def mark(s,k,m,polys,o,u,v,sc=1,off=.012):
    """面にはる印：2Dの多角形を、原点 o・横 u・縦 v の面に置く"""
    o,u,v=V(o),V(u).normalized(),V(v).normalized(); n=u.cross(v)
    for p in polys: s.add(k,[tuple(o+u*(x*sc)+v*(y*sc)+n*off) for x,y in p],[tuple(range(len(p)))],m,bevel=0,line=0)
def SUN(n=7,r=.42):
    a=[(math.cos(math.pi*i/14)*r*.62,math.sin(math.pi*i/14)*r*.62) for i in range(15)]; out=[a]
    for i in range(n): t=math.pi*(i+.5)/n; w=.085; out.append([(math.cos(t-w)*r*.76,math.sin(t-w)*r*.76),(math.cos(t+w)*r*.76,math.sin(t+w)*r*.76),(math.cos(t+w*1.25)*r*1.28,math.sin(t+w*1.25)*r*1.28),(math.cos(t-w*1.25)*r*1.28,math.sin(t-w*1.25)*r*1.28)])
    return out
CASTLE=[[(-.34,-.62),(-.10,-.62),(-.10,-.34),(-.05,-.24),(.05,-.24),(.10,-.34),(.10,-.62),(.34,-.62),(.34,-.44),(.24,-.40),(.20,.12),(.30,.20),(-.30,.20),(-.20,.12),(-.24,-.40),(-.34,-.44)],[(-.34,.24),(.34,.24),(.34,.56),(.20,.56),(.20,.42),(.08,.42),(.08,.56),(-.08,.56),(-.08,.42),(-.20,.42),(-.20,.56),(-.34,.56)]]
CROSS=[[(-.13,-.5),(.13,-.5),(.07,-.07),(-.07,-.07)],[(-.13,.5),(.13,.5),(.07,.07),(-.07,.07)],[(-.5,-.13),(-.5,.13),(-.07,.07),(-.07,-.07)],[(.5,-.13),(.5,.13),(.07,.07),(.07,-.07)],[(-.07,-.07),(.07,-.07),(.07,.07),(-.07,.07)]]
BOXX=[[(-.42,-.42),(.42,-.42),(.42,-.34),(-.42,-.34)],[(-.42,.34),(.42,.34),(.42,.42),(-.42,.42)],[(-.42,-.34),(-.34,-.34),(-.34,.34),(-.42,.34)],[(.34,-.34),(.42,-.34),(.42,.34),(.34,.34)],[(-.30,-.24),(-.24,-.30),(.30,.24),(.24,.30)],[(-.30,.24),(-.24,.30),(.30,-.24),(.24,-.30)]]
CLAW=[[(-.42+i*.30,.62-i*.05),(-.30+i*.30,.30),(-.16+i*.30,-.30),(-.10+i*.30,-.62+i*.06),(-.28+i*.30,-.28),(-.42+i*.30,.26)] for i in range(3)]
STRIPE=[[(-.42,-.62),(-.18,-.62),(.42,.62),(.18,.62)]]
def dome(s,k,m,c,r,sz=1,sy=1,a0=0,a1=90,rot=(0,0,0),line=.03,n=30,t=.10):
    """丸い装甲（お椀形）。a0〜a1 度のところまで"""
    pr=[]; 
    for i in range(11): a=math.radians(a0+(a1-a0)*i/10); pr.append((math.cos(a)*r*sz if False else math.sin(math.pi/2-a)*r*sz if False else math.cos(a)*r*sz,math.sin(a)*r))
    vs=[];fs=[]
    for q in(1,1-t):
        for z,rr in pr: vs+=[(math.cos(2*math.pi*j/n)*max(.001,rr)*q,math.sin(2*math.pi*j/n)*max(.001,rr)*q*sy,z*q) for j in range(n)]
    R_=len(pr)
    for l in(0,1):
        for i in range(R_-1):
            for j in range(n): a=l*R_*n; f=(a+i*n+j,a+i*n+(j+1)%n,a+(i+1)*n+(j+1)%n,a+(i+1)*n+j); fs.append(f if l==0 else f[::-1])
    e=(R_-1)*n; fs+=[(e+j,e+(j+1)%n,R_*n+e+(j+1)%n,R_*n+e+j) for j in range(n)]
    return s.add(k,vs,fs,m,loc=c,rot=rot,bevel=0,line=line,smooth=True)
def ringy(s,k,m,c,r,rr=.06,rot=(0,0,0),sy=1,n=36,a0=0,a1=360,line=.014):
    """輪（ふちどり）"""
    q=(M.Translation(V(c))@M.Rotation(math.radians(rot[2]),4,'Z')@M.Rotation(math.radians(rot[1]),4,'Y')@M.Rotation(math.radians(rot[0]),4,'X')); pts=[tuple(q@V((math.cos(math.radians(a0+(a1-a0)*i/n))*r,math.sin(math.radians(a0+(a1-a0)*i/n))*r*sy,0))) for i in range(n+1)]; tube(s,k,m,pts,rr,line)
def banner(s,k,m,trim,w,z0,z1,y,sway=.10,cut=None,emblem=None,em=None,es=1.,x=0):
    f=lambda u,v:(x+(u-.5)*w*(1+.10*v),y-sway*v*v-.05*math.sin(u*9)*v,z0+(z1-z0)*v); sheet(s,k,m,f,14,10,cut=cut)
    if trim:
        c=cut or (lambda u:1)
        for u in(0.02,.98): tube(s,k,trim,[tuple(V(f(u,q*c(u)))+V((0,-.03,0))) for q in(0,.25,.5,.75,1)],.028,.008)
        tube(s,k,trim,[tuple(V(f(u/10,c(u/10)))+V((0,-.03,0))) for u in range(11)],.028,.008)
        if not cut: [tube(s,k,trim,[tuple(V(f(u/12,1))+V((0,-.03,0))),tuple(V(f(u/12,1))+V((0,-.03,-.14)))],.018,0) for u in range(13)]
    if emblem: p=V(f(.5,.45)); q=V(f(.5,.60)); mark(s,k,em,emblem,tuple(p),(1,0,0),tuple(p-q),es,.05)
