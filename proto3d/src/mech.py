import bpy, math, json
from mathutils import Vector as V, Matrix as M, Quaternion as Q, Euler
D=bpy.data; C=bpy.context
def P(r,f,u): return V((-r,-f,u))       # 右・前・上（機体から見て）
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
# ---------- 材質 ----------
MATS={}
def mat(name,col,rough=.45,metal=.35,emit=0,edge=.55,grime=.25):
    if name in MATS: return MATS[name]
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    b=N['Principled BSDF']; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit:
        b.inputs['Base Color'].default_value=(*col,1); b.inputs['Emission Color'].default_value=(*col,1); b.inputs['Emission Strength'].default_value=emit
    else:
        geo=N.new('ShaderNodeNewGeometry'); bv=N.new('ShaderNodeBevel'); bv.samples=4; bv.inputs['Radius'].default_value=.07
        dot=N.new('ShaderNodeVectorMath'); dot.operation='DOT_PRODUCT'; L.new(geo.outputs['Normal'],dot.inputs[0]); L.new(bv.outputs[0],dot.inputs[1])
        mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=1; mr.inputs[2].default_value=.86; L.new(dot.outputs['Value'],mr.inputs[0])
        tc=N.new('ShaderNodeTexCoord'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6; nz.inputs['Detail'].default_value=6; L.new(tc.outputs['Object'],nz.inputs['Vector'])
        r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.35; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=1-grime; r2.inputs[4].default_value=1.12; L.new(nz.outputs[0],r2.inputs[0])
        base=N.new('ShaderNodeVectorMath'); base.operation='SCALE'; base.inputs[0].default_value=col; L.new(r2.outputs[0],base.inputs['Scale'])
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(*[min(1,c*(1+edge*2.2)+edge*.13) for c in col],1)
        L.new(base.outputs[0],mx.inputs[6]); L.new(mr.outputs[0],mx.inputs[0]); L.new(mx.outputs[2],b.inputs['Base Color'])
    MATS[name]=m; return m
def outline_mat():
    if 'ol' in MATS: return MATS['ol']
    m=D.materials.new('ol'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    o=N.new('ShaderNodeOutputMaterial'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(.004,.005,.009,1)
    t=N.new('ShaderNodeBsdfTransparent'); mx=N.new('ShaderNodeMixShader'); g=N.new('ShaderNodeNewGeometry'); lp=N.new('ShaderNodeLightPath')
    a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; a.use_clamp=True   # カメラから見えて、裏向きの面だけ黒
    inv=N.new('ShaderNodeMath'); inv.operation='MULTIPLY'
    s=N.new('ShaderNodeMath'); s.operation='SUBTRACT'; s.inputs[0].default_value=1
    L.new(g.outputs['Backfacing'],s.inputs[1]); L.new(s.outputs[0],inv.inputs[0]); L.new(lp.outputs['Is Camera Ray'],inv.inputs[1])
    L.new(inv.outputs[0],mx.inputs[0]); L.new(t.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); MATS['ol']=m; return m
def decal_mat():
    if 'eagle' in MATS: return MATS['eagle']
    m=D.materials.new('eagle'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load('/home/claude/proto/eagle.png')
    nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.4; MATS['eagle']=m; return m
# ---------- 部品 ----------
class Mech:
    def __init__(s,name): s.name=name; s.hs=.95 if name=='cal' else 1; s.b={}; s.parts=[]
    def bone(s,k):
        if k not in s.b:
            e=D.objects.new(s.name+'_'+k,None); C.scene.collection.objects.link(e); s.b[k]=e
        return s.b[k]
    def add(s,k,verts,faces,m,loc=(0,0,0),rot=(0,0,0),bevel=.045,line=.05,smooth=False):
        me=D.meshes.new(k); me.from_pydata([V(v) for v in verts],[],faces); me.validate(); 
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
        ob=D.objects.new(k,me); C.scene.collection.objects.link(ob); ob.parent=s.bone(k); ob.location=loc; ob.rotation_euler=[math.radians(a) for a in rot]
        me.materials.append(m)
        if smooth:
            for p in me.polygons: p.use_smooth=True
        if bevel:
            bv=ob.modifiers.new('b','BEVEL'); bv.width=bevel; bv.segments=2; bv.limit_method='ANGLE'; bv.angle_limit=.5
        if line:
            me.materials.append(outline_mat()); so=ob.modifiers.new('o','SOLIDIFY'); so.thickness=line; so.offset=1; so.use_flip_normals=True; so.use_rim=False; so.material_offset=1
            so.use_even_offset=False
        s.parts.append(ob); return ob
    def loft(s,k,m,rings,ch=.22,**kw):
        vs=[];fs=[]
        for r in rings:
            z,w,d=r[:3]; ox,oy=(list(r[3:])+[0,0])[:2]; c=min(w,d)*ch; a,b=w/2,d/2
            vs+=[(ox+x,oy+y,z) for x,y in [(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c)]]
        n=8
        for i in range(len(rings)-1):
            for j in range(n): fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        fs.append(tuple(range(n))); fs.append(tuple(range(len(vs)-n,len(vs)))); return s.add(k,vs,fs,m,**kw)
    def lathe(s,k,m,prof,n=20,sx=1,sy=1,**kw):
        vs=[];fs=[]
        for z,r in prof: vs+=[(math.cos(2*math.pi*j/n)*r*sx,math.sin(2*math.pi*j/n)*r*sy,z) for j in range(n)]
        for i in range(len(prof)-1):
            for j in range(n): fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        fs.append(tuple(range(n))); fs.append(tuple(range(len(vs)-n,len(vs))))
        kw.setdefault('smooth',False); return s.add(k,vs,fs,m,**kw)
    def cyl(s,k,m,r,h,axis='x',n=14,**kw):
        rot={'x':(0,90,0),'y':(90,0,0),'z':(0,0,0)}[axis]; kw.setdefault('rot',rot); return s.lathe(k,m,[(-h/2,r),(h/2,r)],n,**kw)
    def poly(s,k,m,pts,t,taper=1,**kw):   # XZ 平面の板。手前(-Y)へ厚み t
        n=len(pts); cx=sum(p[0] for p in pts)/n; cz=sum(p[1] for p in pts)/n
        vs=[(x,0,z) for x,z in pts]+[(cx+(x-cx)*taper,-t,cz+(z-cz)*taper) for x,z in pts]
        fs=[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return s.add(k,vs,fs,m,**kw)
    def rim(s,k,m,gold,pts,t=.14,rim=.09,**kw):  # 金のふちの付いた板
        n=len(pts); cx=sum(p[0] for p in pts)/n; cz=sum(p[1] for p in pts)/n
        s.poly(k,gold,pts,t,**kw)
        q=[]
        for i in range(n):   # 内側へ同じ幅だけ寄せる
            a,b,c=V(pts[i-1]),V(pts[i]),V(pts[(i+1)%n]); e1=(b-a).normalized(); e2=(c-b).normalized()
            n1=V((-e1.y,e1.x)); n2=V((-e2.y,e2.x)); 
            if n1.dot(V((cx,cz))-b)<0 and n2.dot(V((cx,cz))-b)<0: n1=-n1;n2=-n2
            h=(n1+n2); h=h/max(.35,h.dot(n1)); q.append(tuple(b+h*rim))
        kw2=dict(kw); kw2['line']=.0; kw2['bevel']=.02; return s.poly(k,m,q,t+.05,**kw2)
    def rivets(s,k,m,pts,r=.055,axis='y'):
        for p in pts: s.cyl(k,m,r,.06,axis,8,loc=p,bevel=0,line=0)
    def eagle(s,k,w,h,loc,rot=(0,0,0)):
        ob=s.add(k,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],decal_mat(),loc=loc,rot=rot,bevel=0,line=0)
        uv=ob.data.uv_layers.new(); 
        for lp in ob.data.loops: uv.data[lp.index].uv=[(0,0),(1,0),(1,1),(0,1)][lp.vertex_index]
    # ---------- 姿勢 ----------
    def pose(s,p,yaw=0,off=(0,0,0)):
        base=M.Translation(V(off))@M.Rotation(math.radians(yaw),4,'Z')
        def R(e): return (M.Rotation(math.radians(e[2]),4,'Z')@M.Rotation(math.radians(-e[1]),4,'Y')@M.Rotation(math.radians(e[0]),4,'X'))
        # 回転は (前へ倒す, 右へ倒す, 左へひねる)
        hip=M.Translation(P(*p['hip']))@R(p['hr'])
        tor=hip@M.Translation((0,0,.45))@R(p['tr']); head=tor@M.Translation((0,-.08,2.62))@R(p['hd'])@M.Diagonal((.94,.94,.94,1))
        head=M.Translation((0,0,.1 if s.name=='cal' else .24))@head; head=head@M.Diagonal((s.hs,s.hs,s.hs,1)); out={'hip':hip,'tor':tor,'head':head}
        def frame(a,b,back,at):
            z=(a-b).normalized(); y=(back-z*back.dot(z)).normalized(); x=y.cross(z); m=M((x,y,z)).transposed().to_4x4(); m.translation=at; return m
        def ik(a,t,l1,l2,pole):
            d=t-a; L=min(d.length,l1+l2-.01); L=max(L,abs(l1-l2)+.05); u=d.normalized(); t2=a+u*L
            c=(l1*l1+L*L-l2*l2)/(2*l1*L); h=l1*math.sqrt(max(0,1-c*c)); q=(pole-u*pole.dot(u)).normalized(); return a+u*(l1*c)+q*h,t2
        for sd,sg in (('R',1),('L',-1)):
            a=hip@P(.72*sg,0,-.1); fr,ff,fu,fy,fp=p['f'+sd]
            foot=M.Translation(P(fr,ff,fu+.68))@M.Rotation(math.radians(-fy*sg),4,'Z')@M.Rotation(math.radians(fp),4,'X')
            t=foot.translation; fwd=(hip.to_3x3()@P(.25*sg,1,0))*.5+(foot.to_3x3()@V((0,-1,0)))
            k,t=ik(a,t,2.62,2.42,fwd); foot.translation=t
            th=frame(a,k,-fwd,a); out['th'+sd]=th@M.Diagonal((.96,.96,1.14,1)); out['sh'+sd]=frame(k,t,-fwd,k)@M.Diagonal((.96,.96,1.18,1)); out['ft'+sd]=foot
            q=hip.to_quaternion().slerp(th.to_quaternion(),.62).to_matrix().to_4x4(); q.translation=hip@P(.72*sg,.0,.25); out['sk'+sd]=q
            # 腕
            a=tor@P(1.72*sg,0,2.0); h=tor@P(p['h'+sd][0]*sg,p['h'+sd][1],p['h'+sd][2]); pl=tor.to_3x3()@P(p['e'+sd][0]*sg,p['e'+sd][1],p['e'+sd][2])
            e,h=ik(a,h,1.55,1.6,pl); out['ua'+sd]=frame(a,e,pl,a); out['fa'+sd]=frame(e,h,pl,e)
            q=tor.to_quaternion().slerp(out['ua'+sd].to_quaternion(),.3).to_matrix().to_4x4(); q.translation=a; out['sp'+sd]=q@M.Diagonal((.86,.86,.9,1))
            d=(tor.to_3x3()@P(p['w'+sd][0]*sg,p['w'+sd][1],p['w'+sd][2])).normalized(); up=tor.to_3x3()@P(p['u'+sd][0]*sg,p['u'+sd][1],p['u'+sd][2])
            y=(-(up-d*up.dot(d))).normalized(); x=y.cross(d); m=M((x,y,d)).transposed().to_4x4(); m.translation=h; out['hn'+sd]=m
        # 盾：法線と上向き
        n=(tor.to_3x3()@P(*p['sn'])).normalized(); u=tor.to_3x3()@P(*p['su']); z=(u-n*u.dot(n)).normalized(); y=-n; x=y.cross(z)
        m=M((x,y,z)).transposed().to_4x4(); m.translation=out['faL']@V((0,0,-.85))+n*.62; out['shield']=m
        for k,e in s.b.items():
            if k in out: e.matrix_world=base@out[k]
            elif k in ('sword','rifle','axe'): e.matrix_world=base@out['hnR']
            elif k=='stowG': e.matrix_world=base@out['tor']
            elif k=='stowW': e.matrix_world=base@out['hip']
        w=p['wp']
        for ob in s.parts:
            k=ob.parent.name.split('_',1)[1]
            if k in('sword','rifle','axe'): ob.hide_render=(k!=w)
            elif k=='stowG': ob.hide_render=(w=='rifle')
            elif k=='stowW': ob.hide_render=(w=='axe' if s.name=='zekt' else w!='rifle')
        s.out={k:base@v for k,v in out.items()}; return s.out

def common_leg(s,A,B,J,sg,sd):
    s.loft('th'+sd,J,[(-.1,.7,.7),(-2.3,.55,.6)],line=.04)
    s.loft('th'+sd,A,[(.15,.95,1.05),(-.5,1.16,1.28),(-1.45,1.05,1.15),(-1.8,.82,.9)],ch=.27)
    s.cyl('sh'+sd,J,.42,1.05,'x',16); s.cyl('sh'+sd,B,.24,1.18,'x',12)
    s.loft('sh'+sd,J,[(0,.6,.6),(-2.05,.55,.6)],line=.04)
def fist(s,k,B,J):
    s.loft(k,J,[(-.42,.55,.5),(.42,.55,.5)],ch=.2,rot=(0,0,0),loc=(0,.02,0),bevel=.05)
    for i in range(4): s.loft(k,B,[(-.1,.62,.3),(.1,.62,.3)],ch=.25,loc=(0,-.24,-.33+i*.22),bevel=.03,line=.03)

def head_zekt(s,A,B,J):   # 設定画の頭部詳細：前へ張り出すつば、丸い耳、マスク型の口元、赤い単眼
    k='head'; X=lambda pts,g:[(x*g,y,z) for x,y,z in pts]; sx=.78; ar=lambda t,r,z:(math.cos(t)*r*sx,math.sin(t)*r,z)
    H=mat('z_helm',(.185,.265,.40),.55,.1,edge=.45); H2=mat('z_helm2',(.205,.29,.43),.55,.1,edge=.45); AN_=mat('z_ant',(.045,.085,.15),.4,.5); E=mat('z_eye',(1,.045,.04),emit=1.5)
    s.loft(k,J,[(-.7,.62,.62,0,.12),(.1,.7,.8,0,.05)],line=.02); s.loft(k,J,[(-.12,.8,.9,0,-.12),(.2,.98,1.1,0,-.08),(.62,1.05,1.3,0,-.05)],ch=.25,line=.02)
    s.lathe(k,H,[(.52,.85),(.68,.85),(.86,.80),(1.03,.68),(1.17,.49),(1.26,.27),(1.3,.05)],32,sx=sx,smooth=True,bevel=0,line=.035)
    n=18; an=[math.radians(-25+230*i/n) for i in range(n+1)]; rows=[(.62,.86),(.3,.875),(-.02,.86)]
    vs=[ar(t,r,z) for z,r in rows for t in an]; shell(s,k,H,vs,[(l*(n+1)+i,l*(n+1)+i+1,(l+1)*(n+1)+i+1,(l+1)*(n+1)+i) for l in range(2) for i in range(n)],(0,0,.4),.92,bevel=0,line=.035)
    n=22; an=[math.radians(172+196*i/n) for i in range(n+1)]; fr=[max(0,-math.sin(t)) for t in an]
    vs=[ar(t,.85,.68) for t in an]+[ar(t,1.0+.20*f**1.5,.42+.045*f) for t,f in zip(an,fr)]+[ar(t,.98+.19*f**1.5,.375+.05*f) for t,f in zip(an,fr)]+[ar(t,.80,.58) for t in an]
    N=n+1; fs=[(l*N+i,l*N+i+1,((l+1)%4)*N+i+1,((l+1)%4)*N+i) for l in range(4) for i in range(n)]+[(0,N,2*N,3*N),(n,N+n,2*N+n,3*N+n)]; s.add(k,vs,fs,H2,bevel=0,line=.035)
    tube(s,k,J,[ar(t,.862,.685) for t in an],.010,0)
    s.rivets(k,J,[(-.37,-.77,.76),(.37,-.77,.76)],r=.035)
    s.cyl(k,J,.215,.26,'y',20,loc=(0,-.62,.215),bevel=0,line=.02); s.cyl(k,E,.135,.1,'y',20,loc=(0,-.745,.215),bevel=0,line=0); s.lathe(k,mat('z_eye2',(1,.32,.28),emit=1.6),[(-.02,.055),(.02,.055)],14,loc=(-.025,-.80,.24),rot=(90,0,0),bevel=0,line=0)
    s.add(k,[(-.175,-.80,.05),(.175,-.80,.05),(.135,-.735,-.33),(-.135,-.735,-.33),(-.175,-.6,.05),(.175,-.6,.05),(.135,-.5,-.33),(-.135,-.5,-.33)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],H2,bevel=.012,line=.03)
    for g in(-1,1):
        shell(s,k,H,X([(.17,-.775,.045),(.46,-.50,.20),(.50,-.28,.16),(.47,-.22,-.05),(.33,-.40,-.24),(.13,-.70,-.33)],g),[(0,1,5),(1,4,5),(1,2,3,4)],(0,-.1,0),.86,bevel=.01,line=.03)
        shell(s,k,H,X([(.60,-.42,.42),(.56,-.44,-.02),(.52,-.36,-.13),(.60,.10,-.10),(.67,.10,.42),(.60,-.28,.03)],g),[(0,1,5),(1,2,5),(2,3,5),(3,4,5),(4,0,5)],(0,0,.2),.9,bevel=.01,line=.03)
        s.cyl(k,H,.34,.2,'x',24,loc=(g*.70,.30,.26),bevel=.03,line=.035); s.cyl(k,H2,.25,.1,'x',24,loc=(g*.82,.30,.26),bevel=.02,line=.025)
        s.cyl(k,AN_,.085,.26,'z',10,loc=(g*.76,.46,.60),bevel=.01,line=.025); s.cyl(k,AN_,.062,.28,'z',10,loc=(g*.76,.46,.86),bevel=0,line=.022); s.cyl(k,AN_,.04,.42,'z',8,loc=(g*.76,.46,1.2),bevel=0,line=.022)
def build_zekt():
    s=Mech('zekt'); 
    A=mat('z_blue',(.20,.285,.43)); B=mat('z_dark',(.052,.058,.076)); J=mat('joint',(.028,.03,.036),.5,.6); G=mat('steel',(.42,.45,.5),.3,.7); E=mat('z_eye',(1,.03,.02),emit=7); GD=mat('gun',(.035,.037,.045),.4,.6)
    H=mat('z_light',(.30,.40,.55))
    # 腰
    s.loft('hip',J,[(-.55,.9,.85),(.5,1.25,1.05)]); s.loft('hip',B,[(.1,1.5,1.25),(.5,1.6,1.3)])
    s.poly('hip',A,[(-.42,.42),(.42,.42),(.5,-.55),(.32,-1.05),(-.32,-1.05),(-.5,-.55)],.3,taper=.86,loc=(0,-.62,0)); s.rivets('hip',J,[(-.25,-.95,.2),(.25,-.95,.2)])
    s.loft('hip',A,[(-1.05,1.15,.3,0,.08),(.35,1.05,.35)],loc=(0,.85,0),rot=(6,0,0))
    for sd,sg in(('R',-1),('L',1)):
        s.loft('sk'+sd,A,[(-1.3,.98,.24),(-1.0,1.08,.3),(.15,.86,.32)],loc=(sg*.2,-.82,0),rot=(-7,0,sg*8)); s.rivets('sk'+sd,J,[(sg*.2-.3,-1.06,-.9),(sg*.2+.3,-1.06,-.9)])
        s.loft('sk'+sd,B,[(-1.0,.3,1.15),(.2,.35,1.0)],loc=(sg*.72,0,0),rot=(0,-sg*9,0))
        # 脚
        common_leg(s,A,B,J,sg,sd)
        s.loft('sh'+sd,B,[(.55,.55,.3),(.3,.86,.5),(-.35,.82,.5),(-.62,.5,.35)],loc=(0,-.5,0),rot=(6,0,0))
        s.loft('sh'+sd,A,[(-.35,.98,1.02,0,.05),(-.9,1.24,1.36,0,.08),(-1.75,1.34,1.42),(-2.0,1.2,1.25)],ch=.26)
        s.loft('sh'+sd,H,[(-.5,.5,.16),(-1.6,.62,.2)],loc=(0,-.66,0),line=.03); s.rivets('sh'+sd,J,[(-.2,-.8,-.7),(.2,-.8,-.7),(-.22,-.8,-1.45),(.22,-.8,-1.45)])
        s.loft('ft'+sd,A,[(-.18,1.25,1.0,0,-.35),(.3,.95,.75,0,-.12)],rot=(8,0,0)); s.cyl('ft'+sd,J,.3,1.3,'x',12,loc=(0,.15,-.05))
        s.loft('ft'+sd,B,[(-.68,1.35,2.35,0,-.3),(-.38,1.35,2.3,0,-.3),(.0,.95,1.15,0,-.05)],ch=.2)
        # 腕
        s.cyl('ua'+sd,J,.42,.9,'x',14); s.loft('ua'+sd,J,[(0,.5,.5),(-1.55,.45,.45)],line=.03); s.loft('ua'+sd,A,[(-.35,.86,.86),(-1.25,.8,.8)])
        s.cyl('fa'+sd,B,.36,.85,'x',14); s.loft('fa'+sd,A,[(-.25,.72,.76),(-.6,.98,1.02),(-1.25,.98,1.0),(-1.48,.72,.72)],ch=.25); s.loft('fa'+sd,B,[(-1.1,1.06,.6),(-.8,1.06,.6)],ch=.1,line=.03)
        s.loft('sp'+sd,B,[(-.95,1.3,1.5),(-.7,1.5,1.72),(.45,1.5,1.72),(.85,1.12,1.25)],ch=.17,loc=(sg*.32,0,.1)); s.loft('sp'+sd,A,[(-.12,1.58,1.8),(.02,1.58,1.8)],ch=.17,loc=(sg*.32,0,-.62),line=.03)
        s.eagle('sp'+sd,.92,.5,(sg*.32,-.79,.16)); s.eagle('sp'+sd,1.0,.55,(sg*1.085,0,.16),rot=(0,0,sg*90)); s.rivets('sp'+sd,J,[(sg*.32+x,-.88,.36) for x in(-.5,.5)])
        fist(s,'hn'+sd,B,J)
    # 胴
    s.loft('tor',J,[(-.1,1.1,.9),(.9,1.3,1.0)]); s.loft('tor',A,[(.05,1.55,1.25),(.75,1.85,1.45)],ch=.25)
    s.loft('tor',B,[(.62,1.9,1.5),(1.05,2.55,1.85),(2.05,2.75,1.95),(2.5,1.9,1.35)],ch=.24)
    s.loft('tor',B,[(.0,1.25,.4),(.25,1.55,.5),(1.05,1.6,.5),(1.3,1.3,.3)],ch=.3,loc=(0,-.98,.85),rot=(-4,0,0)); s.rivets('tor',G,[(x,-1.25,z) for x in(-.6,.6) for z in(1.2,1.85)])
    s.loft('tor',A,[(0,.62,.5),(.28,.55,.4)],loc=(-.85,-.6,2.15)); s.loft('tor',A,[(0,.62,.5),(.28,.55,.4)],loc=(.85,-.6,2.15)); s.loft('tor',J,[(2.35,.75,.75),(2.75,.6,.6)])
    # 背中
    s.loft('tor',B,[(.55,1.7,.8),(.8,2.0,.95),(2.2,2.0,.95),(2.5,1.6,.7)],ch=.2,loc=(0,1.2,0)); 
    for x in(-.5,.5):
        s.loft('tor',A,[(1.25,.62,.2),(2.1,.62,.2)],loc=(x,1.72,0)); s.lathe('tor',G,[(-.5,.34),(-.15,.24),(.1,.24)],14,loc=(x,1.45,.5),rot=(18,0,0)); s.lathe('tor',mat('noz',(.9,.3,.08),emit=.7),[(-.02,.2),(0,.2)],12,loc=(x,1.6,.06),rot=(18,0,0),bevel=0,line=0)
    s.cyl('tor',GD,.27,1.5,'z',14,loc=(1.0,1.25,2.6),rot=(-12,0,0)); s.cyl('tor',J,.33,.35,'z',14,loc=(1.0,1.1,3.3),rot=(-12,0,0))
    head_zekt(s,A,B,J)
    # 盾
    pts=[(-.95,1.9),(-.65,2.15),(.65,2.15),(.95,1.9),(.95,-1.75),(.6,-2.15),(-.6,-2.15),(-.95,-1.75)]
    s.poly('shield',B,pts,.16); s.poly('shield',A,[(x*.93,z*.96) for x,z in pts],.3,taper=.93,line=.02); s.eagle('shield',1.45,.85,(0,-.325,.25)); s.loft('shield',J,[(-.16,.75,.1),(.16,.75,.1)],loc=(0,-.3,1.45),line=0); s.rivets('shield',J,[(x,-.31,z) for x in(-.7,.7) for z in(1.7,-1.6)],r=.07)
    s.loft('shield',J,[(-.5,.4,.5),(.5,.4,.5)],loc=(0,.25,0))
    gun(s,GD,J,G,'rifle'); 
    # 斧
    s.cyl('axe',GD,.12,3.3,'z',10,loc=(0,0,.7)); s.loft('axe',J,[(-.25,.3,.42),(.5,.3,.42)],loc=(0,0,2.0))
    s.add('axe',*blade([(-.1,1.65),(-.75,1.25),(-1.35,1.0),(-1.6,1.6),(-1.62,2.3),(-1.35,2.85),(-.7,2.5),(-.1,2.35)],.09),G)
    # しまってある武器：腰の斧
    s.cyl('stowW',GD,.1,1.5,'z',8,loc=(1.15,-.2,-.2),rot=(20,0,0)); s.add('stowW',*blade([(-.1,-.9),(-.7,-1.1),(-.9,-.6),(-.75,-.15),(-.1,-.3)],.07),G,loc=(1.17,0,-.1),line=.04)
    s.tip={'rifle':(0,0,3.45),'axe':(0,-1.5,1.95)}; s.base={'rifle':(0,0,0),'axe':(0,0,1.2)}; s.noz=[(-.5,1.68,-.1),(.5,1.68,-.1)]
    return s
def blade(pts,t):  # YZ 平面の刃
    n=len(pts); vs=[(-t,y,z) for y,z in pts]+[(t,y,z) for y,z in pts]
    return vs,[tuple(range(n)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
def gun(s,GD,J,G,k,loc=(0,0,0),rot=(0,0,0)):
    # +Z が銃口、-Y が上
    a=dict(loc=loc,rot=rot)
    s.loft(k,GD,[(-1.0,.34,.62,0,-.38),(1.5,.36,.66,0,-.42),(1.75,.28,.4,0,-.45)],ch=.15,**a)
    s.loft(k,J,[(-1.9,.3,.72,0,-.25),(-1.0,.24,.4,0,-.35)],ch=.15,**a); s.loft(k,J,[(-.2,.26,.3,0,.05),(.2,.26,.3,0,.05)],**a)
    s.loft(k,J,[(.65,.26,.75,0,.2),(1.05,.26,.75,0,.24)],ch=.1,**a); s.lathe(k,J,[(1.6,.1),(3.1,.1),(3.1,.16),(3.45,.16)],12,**{**a,'loc':(loc[0],loc[1]-(.45 if not any(rot) else 0),loc[2])} if not any(rot) else a)
    if not any(rot): s.cyl(k,J,.13,.95,'z',10,loc=(0,-.85,.4)); s.loft(k,G,[(-.5,.38,.08),(1.2,.38,.08)],loc=(0,-.45,0),line=0)
def shell(s,k,m,vs,fs,c,t=.87,**kw):   # 面のならびに厚みをつける
    n=len(vs); c=V(c); inn=[tuple(c+(V(v)-c)*t) for v in vs]; ed={}
    for f in fs:
        for i in range(len(f)): e=(f[i],f[(i+1)%len(f)]); key=tuple(sorted(e)); ed.setdefault(key,[]).append(e)
    F=[tuple(f) for f in fs]+[tuple(n+i for i in reversed(f)) for f in fs]+[(e[0][1],e[0][0],n+e[0][0],n+e[0][1]) for e in ed.values() if len(e)==1]
    return s.add(k,list(vs)+inn,F,m,**kw)
def tube(s,k,m,pts,r=.026,line=.012):
    for p,q in zip(pts,pts[1:]):
        p,q=V(p),V(q); d=(q-p); L=d.length; e=d.to_track_quat('Z','Y').to_euler(); s.lathe(k,m,[(-r*.4,r),(L+r*.4,r)],6,loc=tuple(p),rot=[math.degrees(x) for x in e],bevel=0,line=line)
def head_cal(s,A,A2,B,J,Y,E):
    k='head'; X=lambda pts,g:[(x*g,y,z) for x,y,z in pts]
    s.loft(k,J,[(-.45,.55,.55,0,.1),(.2,.7,.75,0,.1)],line=.02)
    s.lathe(k,A,[(.25,.7),(.6,.71),(.92,.64),(1.16,.48),(1.32,.27),(1.38,.06)],28,sx=.8,sy=1.0,loc=(0,.08,0),smooth=True,bevel=0,line=.035)
    # うなじを守る、すそ広がりの板
    n=14; an=[math.radians(-12+204*i/n) for i in range(n+1)]; rows=[(.86,.66),(.5,.73),(.22,.77),(.02,.86)]
    vs=[(math.cos(t)*r*.82,.08+math.sin(t)*r,z) for z,r in rows for t in an]; fs=[(l*(n+1)+i,l*(n+1)+i+1,(l+1)*(n+1)+i+1,(l+1)*(n+1)+i) for l in range(3) for i in range(n)]
    shell(s,k,A2,vs,fs,(0,.08,.5),.92,bevel=0,line=.035); tube(s,k,Y,[(math.cos(t)*.87*.82,.08+math.sin(t)*.87,.045) for t in an],.034)
    tube(s,k,Y,[(math.cos(t)*.665*.82,.08+math.sin(t)*.675,.88) for t in an[2:-2]],.014,0)
    for g in(-1,1):
        # ひさし（まん中が前へとがる）
        o=[(0,-.64,1.2),(0,-.88,.56),(.34,-.60,.67),(.60,-.26,.77),(.655,.1,.74),(.63,.14,1.02),(.54,-.26,1.08),(.3,-.5,1.16)]
        shell(s,k,A2,X(o,g),[(0,1,2,7),(7,2,3,6),(6,3,4,5)],(0,.1,.85),.86,bevel=.012,line=.035)
        tube(s,k,Y,X([o[1],o[2],o[3],o[4]],g),.027)
        # ほおの板（あいだがT字のすき間）
        c=[(.088,-.79,.40),(.27,-.63,.475),(.52,-.33,.60),(.60,.02,.6),(.56,.02,.2),(.40,-.2,-.06),(.21,-.47,-.27),(.0,-.68,-.42),(.0,-.72,-.17),(.075,-.74,-.1),(.35,-.5,.12)]
        shell(s,k,A,X(c,g),[(10,i,(i+1)%10) for i in range(10)],(0,.15,.1),.88,bevel=.01,line=.03)
        tube(s,k,Y,X([c[2],c[1],c[0],c[9]],g),.015,0); tube(s,k,Y,X([c[9],c[7],c[6],c[5],c[4]],g),.021,.01)
        tube(s,k,Y,X([(.47,-.375,.52),(.43,-.40,.28),(.50,-.24,.14),(.48,-.16,.03)],g),.013,0)
        # 光る目：細く、外へ向かって上がる
        s.add(k,X([(0,-.735,.585),(.27,-.58,.64),(.50,-.31,.72),(.50,-.31,.60),(.27,-.58,.49),(0,-.735,.38)],g),[(0,1,4,5),(1,2,3,4)],E,bevel=0,line=0)
        # こめかみの丸い留め具と耳の板
        s.cyl(k,A2,.17,.12,'x',14,loc=(g*.64,.12,.8),line=.025); s.cyl(k,Y,.06,.15,'x',10,loc=(g*.65,.12,.8),bevel=0,line=0)
        e=[(.665,-.02,.72),(.665,.32,.72),(.70,.36,.06),(.70,.06,.02)]; shell(s,k,A2,X(e,g),[(0,1,2,3)],(0,.15,.4),.93,bevel=.012,line=.03); tube(s,k,Y,X([e[2],e[3]],g),.03)
    s.add(k,[(-.1,-.735,.5),(.1,-.735,.5),(.085,-.695,-.14),(-.085,-.695,-.14)],[(0,1,2,3)],E,bevel=0,line=0)
    tube(s,k,Y,[(0,-.65,1.2),(0,-.895,.555)],.04)
    # とさかと羽根の根元
    s.add(k,*blade([(-.5,1.14),(-.40,1.42),(-.16,1.72),(-.02,1.76),(.0,1.3)],.075),A2,line=.035); s.lathe(k,A2,[(1.22,.17),(1.5,.13)],12,loc=(0,.12,0),line=.03); s.lathe(k,Y,[(1.46,.15),(1.56,.15)],12,loc=(0,.12,0),line=.02,bevel=0)
def build_cal():
    s=Mech('cal')
    A=mat('c_black',(.052,.058,.08),.36,.45,edge=.5); A2=mat('c_blk2',(.078,.086,.115),.36,.45,edge=.5); B=mat('c_deep',(.03,.033,.045),.4,.5); J=mat('joint',(.028,.03,.036),.5,.6)
    Y=mat('gold',(.66,.345,.06),.28,.75,edge=.4,grime=.12); G=mat('steel',(.42,.45,.5),.3,.7); SV=mat('silver',(.62,.68,.78),.18,.85,edge=.3,grime=.1); E=mat('c_eye',(1,.41,.035),emit=1.3); GD=mat('gun',(.035,.037,.045),.4,.6)
    s.loft('hip',J,[(-.55,.9,.85),(.5,1.25,1.05)]); s.loft('hip',A,[(.1,1.45,1.2),(.5,1.55,1.25)]); s.loft('hip',Y,[(.42,1.6,1.3),(.5,1.6,1.3)],line=.03,bevel=.02)
    s.rim('hip',A2,Y,[(-.42,.42),(.42,.42),(.42,-.95),(0,-1.25),(-.42,-.95)],.2,loc=(0,-.68,0))
    s.rim('hip',A,Y,[(-.5,.35),(.5,.35),(.6,-1.0),(-.6,-1.0)],.18,loc=(0,.85,0),rot=(-8,0,180))
    for sd,sg in(('R',-1),('L',1)):
        s.rim('sk'+sd,A2,Y,[(-.42,.15),(.42,.15),(.55,-1.05),(.3,-1.4),(-.4,-1.3),(-.5,-1.0)],.17,loc=(sg*.22,-.72,0),rot=(-9,0,sg*12))
        s.loft('sk'+sd,A,[(-1.3,.26,.85),(-1.0,.32,1.1),(.2,.34,.95)],loc=(sg*.74,0,0),rot=(0,-sg*12,0)); s.loft('sk'+sd,B,[(-1.0,.3,.42),(.0,.3,.42)],loc=(sg*1.0,.2,-.1),rot=(0,-sg*12,0))
        s.rim('sk'+sd,A,Y,[(-.4,.15),(.4,.15),(.5,-1.1),(-.5,-1.1)],.16,loc=(sg*.25,.72,0),rot=(-10,0,180-sg*14))
        common_leg(s,A,Y,J,sg,sd)
        s.rim('sh'+sd,A2,Y,[(0,.72),(.4,.35),(.42,-.35),(0,-.72),(-.42,-.35),(-.4,.35)],.22,loc=(0,-.42,0),rot=(5,0,0),taper=.85)
        s.loft('sh'+sd,A,[(-.4,.92,.98,0,.05),(-.9,1.12,1.28,0,.1),(-1.75,1.28,1.36),(-2.0,1.15,1.2)],ch=.26); s.loft('sh'+sd,Y,[(-1.98,1.36,1.42),(-1.84,1.36,1.42)],ch=.26,line=.03,bevel=.02)
        s.rim('sh'+sd,A2,Y,[(-.36,-.55),(.36,-.55),(.56,-1.6),(0,-2.05),(-.56,-1.6)],.16,loc=(0,-.62,0))
        s.loft('ft'+sd,A2,[(-.2,1.12,1.0,0,-.38),(.28,.85,.7,0,-.12)],rot=(8,0,0)); s.cyl('ft'+sd,J,.28,1.2,'x',12,loc=(0,.15,-.02)); s.cyl('ft'+sd,Y,.15,1.26,'x',10,loc=(0,.15,-.02),line=.02)
        s.loft('ft'+sd,A,[(-.68,1.25,2.35,0,-.32),(-.4,1.22,2.25,0,-.3),(.0,.85,1.0,0,-.02)],ch=.24); 
        s.cyl('ua'+sd,J,.4,.9,'x',14); s.loft('ua'+sd,J,[(0,.48,.48),(-1.55,.42,.42)],line=.03); s.loft('ua'+sd,A,[(-.45,.78,.78),(-1.2,.74,.74)])
        s.cyl('fa'+sd,J,.35,.8,'x',14); s.cyl('fa'+sd,Y,.18,.88,'x',10,line=.02); s.loft('fa'+sd,A,[(-.22,.66,.7),(-.55,.92,.96),(-1.2,.9,.92),(-1.45,.68,.68)],ch=.27); s.loft('fa'+sd,Y,[(-1.32,.9,.92),(-1.2,.95,.97)],ch=.27,line=.03,bevel=.02)
        # 肩：三段の騎士の肩当て
        s.loft('sp'+sd,B,[(-.95,1.05,1.3),(.1,1.3,1.5)],ch=.22,loc=(sg*.25,0,0))
        s.loft('sp'+sd,A,[(-.55,1.35,1.7,sg*.25,0),(.1,1.5,1.85,sg*.12,0),(.62,1.35,1.65,0,0),(.95,.95,1.15,-sg*.12,0)],ch=.2,loc=(sg*.28,0,.05),rot=(0,sg*10,0)); s.loft('sp'+sd,Y,[(-.62,1.4,1.76,sg*.25,0),(-.48,1.42,1.78,sg*.25,0)],ch=.2,loc=(sg*.28,0,.05),rot=(0,sg*10,0),line=.03,bevel=.02)
        s.loft('sp'+sd,Y,[(.55,1.42,1.72),(.66,1.38,1.68)],ch=.2,loc=(sg*.28,0,.05),rot=(0,sg*10,0),line=.03,bevel=.02)
        for q in(0,180): s.rim('sp'+sd,A2,Y,[(-.45,.42),(.45,.42),(.5,-.3),(0,-.62),(-.5,-.3)],.1,rim=.08,loc=(sg*.4,-.88 if q==0 else .88,.15),rot=(0,0,q))
        fist(s,'hn'+sd,B,J)
    s.loft('tor',J,[(-.1,1.05,.85),(.9,1.25,.95)]); s.loft('tor',A,[(.05,1.4,1.12),(.35,1.55,1.25),(.75,1.7,1.35)],ch=.28)
    s.loft('tor',A,[(.62,1.75,1.35),(1.05,2.4,1.7),(2.05,2.6,1.75),(2.5,1.7,1.2)],ch=.25); 
    for sg in(-1,1):
        s.rim('tor',A2,Y,[(sg*.04,1.0),(sg*1.1,1.3),(sg*1.2,2.0),(sg*.85,2.3),(sg*.04,2.15)],.2,loc=(0,-.78,0),rot=(-3,0,sg*7))
    s.rim('tor',A2,Y,[(-.3,.95),(.3,.95),(.38,.25),(0,-.1),(-.38,.25)],.16,loc=(0,-.68,0)); s.loft('tor',J,[(2.35,.7,.7),(2.75,.55,.55)]); s.loft('tor',Y,[(2.42,1.3,1.05),(2.55,1.2,.95)],line=.03)
    s.loft('tor',B,[(.45,1.5,.7),(.75,1.85,.9),(2.2,1.85,.9),(2.5,1.4,.6)],ch=.22,loc=(0,1.1,0)); s.rim('tor',A2,Y,[(-.62,2.2),(.62,2.2),(.72,1.2),(0,.8),(-.72,1.2)],.1,loc=(0,1.52,0),rot=(0,0,180))
    for x in(-.55,.55): s.lathe('tor',G,[(-.55,.36),(-.15,.25),(.1,.25)],14,loc=(x,1.35,.45),rot=(18,0,0)); s.lathe('tor',Y,[(-.56,.4),(-.46,.4)],14,loc=(x,1.35,.45),rot=(18,0,0),line=.02,bevel=0); s.lathe('tor',mat('noz',(.9,.3,.08),emit=.7),[(-.02,.2),(0,.2)],12,loc=(x,1.5,-.02),rot=(18,0,0),bevel=0,line=0)
    # 頭：大兜（設定画の頭部詳細に合わせる）
    head_cal(s,A,A2,B,J,Y,E)
    # 羽根飾り
    F=mat('plume',(.70,.72,.79),.85,0,edge=.1,grime=.3); s.pl=[]
    for i in range(34):
        cu=D.curves.new('p','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=2; sp=cu.splines.new('NURBS'); sp.points.add(5); sp.use_endpoint_u=True; sp.order_u=4; cu.materials.append(F); cu.materials.append(outline_mat())
        ob=D.objects.new('plume',cu); C.scene.collection.objects.link(ob); so=ob.modifiers.new('o','SOLIDIFY'); so.thickness=.022; so.offset=1; so.use_flip_normals=True; so.use_rim=False; so.material_offset=1; s.pl.append(ob)
    # 盾（凧形）
    o=[(0,2.35),(.55,2.05),(1.05,1.75),(1.0,.2),(.62,-1.7),(0,-3.1),(-.62,-1.7),(-1.0,.2),(-1.05,1.75),(-.55,2.05)]
    s.rim('shield',A,Y,o,.2,rim=.13); s.poly('shield',A2,[(0,2.0),(.3,1.6),(.28,-1.4),(0,-2.5),(-.28,-1.4),(-.3,1.6)],.1,taper=.5,loc=(0,-.24,0),line=0,bevel=.03); s.eagle('shield',1.62,1.15,(0,-.36,.65)); s.loft('shield',J,[(-.5,.4,.5),(.5,.4,.5)],loc=(0,.22,0))
    # 剣
    s.cyl('sword',J,.11,1.2,'z',10,loc=(0,0,-.1)); s.lathe('sword',Y,[(-.12,.1),(0,.18),(.12,.1)],10,loc=(0,0,-.8)); s.loft('sword',Y,[(-.1,.22,1.35),(.1,.22,1.2)],loc=(0,0,.62),ch=.3); 
    v=[(0,-.24,.7),(.09,0,.7),(0,.24,.7),(-.09,0,.7),(0,-.2,3.9),(.07,0,3.9),(0,.2,3.9),(-.07,0,3.9),(0,0,4.7)]
    s.add('sword',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8),(0,1,2,3)],SV,bevel=0,line=.045)
    gun(s,GD,J,Y,'rifle')
    s.cyl('stowG',GD,.16,3.6,'z',10,loc=(-1.05,1.35,2.2),rot=(-6,0,0)); s.loft('stowG',GD,[(-1,.4,.6),(.9,.4,.6)],loc=(-1.05,1.45,1.6),rot=(-6,0,0)); s.cyl('stowG',J,.22,.5,'z',10,loc=(-1.05,1.15,3.9),rot=(-6,0,0))
    s.cyl('stowW',J,.1,.8,'z',8,loc=(1.2,-.1,.4),rot=(-25,0,0)); s.loft('stowW',Y,[(-.08,.2,.8),(.08,.2,.8)],loc=(1.2,.05,.0),rot=(-25,0,0)); s.loft('stowW',B,[(-2.8,.12,.25),(0,.18,.42)],loc=(1.2,.08,-.05),rot=(-25,0,0))
    s.tip={'rifle':(0,-.45,3.45),'sword':(0,0,4.65)}; s.base={'rifle':(0,0,0),'sword':(0,0,1.0)}; s.noz=[(-.55,1.55,-.15),(.55,1.55,-.15)]
    return s
def plume(s,wind,ph):
    """wind: 根元から先へなびく向き（世界座標）"""
    h=s.out['head']; import random; rn=random.Random(4); r3=h.to_3x3(); w=V(wind); wl=min(1.6,w.length)
    root=h@V((0,.12,1.5)); up=(r3@V((0,.12,1))).normalized(); bk=(r3@V((0,1,0))).normalized(); sd=(r3@V((1,0,0))).normalized(); n=len(s.pl)
    for i,ob in enumerate(s.pl):
        a=(i/(n-1)-.5)*2; ln=1.02-abs(a)*.12+rn.uniform(-.34,.12); j=rn.uniform(-1,1); lay=rn.uniform(-1,1)
        for t in range(6):
            q=t/5; sw=math.sin(ph+q*3+j*.6)*.13*q; g=q*ln
            p=root+up*(.62*math.sin(min(1,g)*2.7))+bk*(1.3*g*(1-.18*g))+w*(g*g*1.15)-V((0,0,1))*(g*g*(1.75-.75*min(1,wl/1.6)))+sd*(a*.42*math.sin(q*2.2)+sw)+(up*.8+bk*.4)*(lay*.30*math.sin(q*2.5))
            sp=ob.data.splines[0].points[t]; sp.co=(*p,1); sp.radius=[.09,.15,.17,.14,.085,.006][t]
def scene(res,scale,elev,samples=24,center=(0,0,4.2)):
    s=C.scene; s.render.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.max_bounces=4; s.cycles.transparent_max_bounces=40; s.render.film_transparent=True
    s.render.resolution_x,s.render.resolution_y=res; s.view_settings.view_transform='Standard'; s.render.use_persistent_data=True; s.render.threads_mode='FIXED'; s.render.threads=2
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    cam=D.objects.new('cam',D.cameras.new('cam')); s.collection.objects.link(cam); s.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=scale; cam.data.clip_end=500
    e=math.radians(elev); d=V((0,math.cos(e),-math.sin(e))); cam.location=V(center)-d*160; cam.rotation_euler=(math.pi/2-e,0,0)
    def sun(rot,st,col,ang=3):
        l=D.lights.new('s','SUN'); l.energy=st; l.color=col; l.angle=math.radians(ang); o=D.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=[math.radians(a) for a in rot]; return o
    sun((48,0,-38),4.2,(1,.95,.86)); r=sun((-62,0,-30),2.2,(.6,.78,1)); r.data.use_shadow=False
    w=D.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.9,1); w.node_tree.nodes['Background'].inputs[1].default_value=.75
    return cam
def catcher():
    me=D.meshes.new('g'); me.from_pydata([(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[],[(0,1,2,3)]); o=D.objects.new('g',me); C.scene.collection.objects.link(o); o.is_shadow_catcher=True; return o
IDLE_C=dict(hip=(0,0,5.35),hr=(0,0,0),tr=(3,0,-12),hd=(0,0,10),fR=(1.15,-.35,0,22,0),fL=(1*-1.15,.55,0,18,0),
  hR=(2.25,.55,-.3),eR=(.6,-1,0),wR=(.8,.5,-.5),uR=(0,.6,.8), hL=(1.9,.75,.35),eL=(.7,-1,0),wL=(0,1,0),uL=(0,0,1), sn=(-.45,1,0),su=(0,0,1),wp='sword',wind=(0,.35,0),ph=0.)
IDLE_Z=dict(IDLE_C,wp='rifle',hR=(1.9,.9,-.1),wR=(-.1,1,-.35),uR=(0,.35,1),sn=(-.75,.9,0),hd=(-9,0,12),hL=(2.05,.6,.3))
