import math,random
import bpy
from mathutils import Vector as V, noise
D=bpy.data; C=bpy.context; TM={}
def leafmat(n,dark,mid,tip,trans=.25):
    if n in TM: return TM[n]
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.75; b.inputs['Specular IOR Level'].default_value=.2
    a=N.new('ShaderNodeVertexColor'); a.layer_name='c'; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].color=(*dark,1); e[1].color=(*tip,1); k=e.new(.5); k.color=(*mid,1)
    L.new(a.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); t=N.new('ShaderNodeBsdfTranslucent'); L.new(r.outputs[0],t.inputs[0]); mx=N.new('ShaderNodeMixShader'); mx.inputs[0].default_value=trans
    L.new(b.outputs[0],mx.inputs[1]); L.new(t.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],N['Material Output'].inputs[0]); TM[n]=m; return m
def bark():
    if 'bark' in TM: return TM['bark']
    m=D.materials.new('bark2'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.95
    tc=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,5,.9); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=1.3; z.inputs['Detail'].default_value=6; r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(.035,.022,.014,1); r.color_ramp.elements[1].color=(.20,.135,.085,1)
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.15
    L.new(tc.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],z.inputs['Vector']); L.new(z.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); L.new(z.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); TM['bark']=m; return m
def obj(n,vs,fs,m,cols=None,nrm=None,smooth=False):
    me=D.meshes.new(n); me.from_pydata(vs,[],fs); me.materials.append(m)
    if cols: a=me.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',[x for c in cols for x in(c,c,c,1)])
    if smooth or nrm:
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if nrm: me.normals_split_custom_set_from_vertices(nrm)
    o=D.objects.new(n,me); C.scene.collection.objects.link(o); return o
def limb(vs,fs,pts,rs,n=8,rn=None):
    base=len(vs)
    for i,(p,r) in enumerate(zip(pts,rs)):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]).normalized(); x=d.orthogonal().normalized(); y=d.cross(x)
        for j in range(n): a=j/n*6.283; q=r*(1+(rn.uniform(-.1,.1) if rn else 0)); vs.append(tuple(p+x*math.cos(a)*q+y*math.sin(a)*q))
    for i in range(len(pts)-1):
        for j in range(n): fs.append((base+i*n+j,base+i*n+(j+1)%n,base+(i+1)*n+(j+1)%n,base+(i+1)*n+j))
def conifer2(x,y,z,s,seed,tall=1.0,pal=0):
    """もみの木：枝を段々に出し、枝ごとに針葉の房を左右へたらす"""
    rn=random.Random(seed); o=V((x,y,z)); H=7.6*s*tall; lean=V((rn.uniform(-.02,.02),rn.uniform(-.02,.02),1)); tr=[],[]
    limb(*tr,[o+lean*(H*t) for t in(-.02,.05,.3,.6,.97)],[.34*s,.24*s,.17*s,.10*s,.02*s],9,rn)
    for q in range(5): a=q*1.257+rn.uniform(-.3,.3); limb(*tr,[o+V((0,0,.35*s)),o+V((math.cos(a)*.35*s,math.sin(a)*.35*s,.1*s)),o+V((math.cos(a)*.62*s,math.sin(a)*.62*s,-.06*s))],[.13*s,.10*s,.03*s],6)
    obj('trunk',*tr,bark(),smooth=True); vs=[];fs=[];cs=[]
    n=int(128*tall); ga=2.39996
    for b in range(n):
        t=b/(n-1); h=H*(.13+.85*t**.92); R=(2.0*(1-t)**.82+.12)*s*rn.uniform(.70,1.14)/tall**.35; a=b*ga+rn.uniform(-.25,.25); u=V((math.cos(a),math.sin(a),0)); sd=V((-u.y,u.x,0)); p0=o+lean*h; dr=.42-.5*t
        m=max(5,int(R/s*11)); shade=rn.uniform(-.10,.10)
        for k in range(m+1):
            f=(k+.6)/(m+.6); c=p0+u*(R*f)+V((0,0,1))*(-dr*R*f*f+.10*R*math.sin(f*3)); wd=(.36*(1-f)**.7+.10)*min(R,1.3*s); L=.25*s*(1-.3*f)
            for g in(-1,1,0):
                tip=c+(u*(L*1.3) if g==0 else u*(L*.75)+sd*(g*wd))+V((0,0,-.16*s*rn.uniform(.5,1.4))); w=sd*(.055*s) if g==0 else u*(.062*s); bs=len(vs); mid=c.lerp(tip,.5)+V((0,0,.05*s))
                vs+= [tuple(c-w*.5),tuple(c+w*.5),tuple(mid+w),tuple(tip),tuple(mid-w)]; fs.append((bs,bs+1,bs+2,bs+3,bs+4)); q=.12+.55*f*f+shade+.15*t; cs+=[q,q,q+.14,min(1,q+.42),q+.14]
    P=[((.008,.026,.010),(.034,.092,.024),(.135,.25,.055)),((.008,.026,.016),(.026,.082,.036),(.10,.215,.08)),((.012,.028,.008),(.048,.10,.020),(.17,.26,.05))][pal]
    obj('leaf',vs,fs,leafmat('con%d'%pal,*P),[max(0,min(1,c)) for c in cs])
def broad2(x,y,z,s,seed,pal=0):
    """広葉樹：幹から枝分かれし、葉のかたまりを枝先に付ける。葉は1枚ずつ"""
    rn=random.Random(seed); o=V((x,y,z)); tr=[],[]; top=o+V((rn.uniform(-.2,.2)*s,rn.uniform(-.2,.2)*s,2.5*s)); limb(*tr,[o+V((0,0,-.05)),o+V((0,0,.25*s)),o.lerp(top,.5),top],[.50*s,.32*s,.25*s,.20*s],10,rn)
    for q in range(6): a=q*1.05+rn.uniform(-.3,.3); limb(*tr,[o+V((0,0,.45*s)),o+V((math.cos(a)*.42*s,math.sin(a)*.42*s,.13*s)),o+V((math.cos(a)*.8*s,math.sin(a)*.8*s,-.07*s))],[.16*s,.12*s,.03*s],6)
    bl=[]; 
    for q in range(9): a=q*2.4+rn.uniform(-.3,.3); r=rn.uniform(.95,1.45)*s*(1 if q<6 else .5); hh=(rn.uniform(2.9,3.7) if q<6 else rn.uniform(4.1,4.7))*s; bl.append((o+V((math.cos(a)*r,math.sin(a)*r,hh)),rn.uniform(.78,1.05)*s))
    bl.append((o+V((0,0,3.9*s)),1.25*s))
    for c,r in bl[:7]: limb(*tr,[o.lerp(top,.72),o.lerp(c,.6)+V((0,0,.35*s)),c],[.13*s,.08*s,.03*s],6)
    obj('trunk',*tr,bark(),smooth=True); vs=[];fs=[];cs=[];ns=[]; cen=o+V((0,0,3.6*s)); iv=[],[]
    for c,r in bl:
        off=V((rn.uniform(0,99),0,0)); sh=rn.uniform(-.09,.09)
        for i in range(int(1250*(r/s)**2)):
            zz=rn.uniform(-.75,1); a=rn.uniform(0,6.283); q=math.sqrt(max(0,1-zz*zz)); d=V((math.cos(a)*q,math.sin(a)*q,zz)); bump=noise.noise(d*2.6+off); p=c+d*(r*(1+.26*bump+rn.uniform(-.16,.05)))
            if any((p-c2).length<r2*.72 for c2,r2 in bl if c2 is not c): continue
            nn=(d+V((rn.gauss(0,.5),rn.gauss(0,.5),rn.gauss(0,.5)))).normalized(); e=nn.orthogonal().normalized(); g=nn.cross(e); t=rn.uniform(0,6.28); e,g=e*math.cos(t)+g*math.sin(t),g*math.cos(t)-e*math.sin(t); l=.125*s*rn.uniform(.75,1.25); w=l*.56; bs=len(vs)
            vs+=[tuple(p-e*l),tuple(p+g*w),tuple(p+e*l),tuple(p-g*w)]; fs.append((bs,bs+3,bs+2,bs+1)); k=.40+.30*bump*1.6+sh+.20*d.z+.10*(p-cen).normalized().z+rn.uniform(-.13,.13); cs+=[k-.06,k,k+.10,k]; m=(d*.75+(p-cen).normalized()*.5+V((0,0,.12))).normalized(); ns+=[tuple(m)]*4
    P=[((.016,.046,.010),(.07,.165,.026),(.25,.38,.065)),((.024,.044,.008),(.11,.175,.024),(.33,.39,.07))][pal]
    obj('leaf',vs,fs,leafmat('br%d'%pal,*P,trans=.18),[max(0,min(1,c)) for c in cs],ns)
def bush2(x,y,z,s,seed):
    rn=random.Random(seed); vs=[];fs=[];cs=[];ns=[]
    for b in range(4):
        c=V((x+rn.uniform(-.6,.6)*s,y+rn.uniform(-.5,.5)*s,z+.28*s)); r=rn.uniform(.45,.68)*s
        for i in range(330):
            zz=rn.uniform(-.2,1); a=rn.uniform(0,6.283); q=math.sqrt(1-zz*zz); d=V((math.cos(a)*q,math.sin(a)*q,zz)); p=c+d*r*rn.uniform(.82,1.08); nn=(d+V((rn.gauss(0,.5),rn.gauss(0,.5),rn.gauss(0,.5)))).normalized(); e=nn.orthogonal().normalized(); g=nn.cross(e); l=.13*s*rn.uniform(.8,1.3); bs=len(vs)
            vs+=[tuple(p-e*l),tuple(p+g*l*.55),tuple(p+e*l),tuple(p-g*l*.55)]; fs.append((bs,bs+3,bs+2,bs+1)); k=.34+.34*zz+rn.uniform(-.14,.14); cs+=[k]*4; ns+=[tuple(d)]*4
    obj('leaf',vs,fs,leafmat('br0',(.016,.046,.010),(.07,.165,.026),(.25,.38,.065),trans=.18),[max(0,min(1,c)) for c in cs],ns)
KIND={ # 形：樹冠の中心の高さ, 横の広がり, 縦, 枝下の高さ, 房の数, 房の大きさ
 'oak':  dict(cz=3.85,rx=2.75,rz=1.75,clear=1.15,n=31,pad=.80,flat=.56,tr=.33,pal=0,low=-.10),   # どっしり横に広い
 'beech':dict(cz=4.5,rx=1.8,rz=2.45,clear=1.5,n=31,pad=.70,flat=.60,tr=.22,pal=1,low=-.42),   # 背の高い卵形
 'young':dict(cz=3.1, rx=1.1,rz=1.55,clear=1.15,n=15,pad=.52,flat=.64,tr=.11,pal=1,low=-.45)}
def broad3(x,y,z,s,seed,kind='oak'):
    """広葉樹：枝先に葉の房（パッド）を置き、いちばん近い枝から枝を伸ばしてつなぐ。太さは先につながる枝の数で決める"""
    k=KIND[kind]; rn=random.Random(seed); o=V((x,y,z)); off=V((rn.uniform(0,50),)*3); bend=V((rn.uniform(-.28,.28),rn.uniform(-.28,.28),0)); cen=V((bend.x*1.2,bend.y*1.2,k['cz']))
    # 房の置き場所：樹冠の外側を中心に、間をあけて
    pads=[]; t=0
    while len(pads)<k['n'] and t<9000:
        t+=1; zz=rn.uniform(k['low'],1); a=rn.uniform(0,6.283); q=math.sqrt(max(0,1-zz*zz)); d=V((math.cos(a)*q,math.sin(a)*q,zz)); e=1+.62*noise.noise(d*1.5+off); f=rn.uniform(.80,1.0) if rn.random()<.78 else rn.uniform(.35,.75)
        p=cen+V((d.x*k['rx'],d.y*k['rx'],d.z*k['rz']*(1 if zz>0 else .72)))*(e*f)
        if p.z<k['clear']+.95: continue
        if any((p-b[0]).length<k['pad']*1.26 for b in pads): continue
        pads.append((p,k['pad']*rn.uniform(.72,1.15)*(.85+.25*f)))
    # 枝の骨組み
    N=[]; par=[]; 
    def node(p,q): N.append(p); par.append(q); return len(N)-1
    m=7; last=-1; top=cen.z+k['rz']*.35
    for i in range(m+1): f=i/m; last=node(V((bend.x*math.sin(f*2.6)*1.1,bend.y*math.sin(f*2.2)*1.1,top*f)),last)
    trunk=last+1; tips=[]
    for p,r in sorted(pads,key=lambda b:(V((b[0].x,b[0].y,0))).length+abs(b[0].z-k['clear'])*.35):
        best=None
        for i,c in enumerate(N):
            if c.z<k['clear']*.92: continue
            d=p-c; up=d.z/max(.01,d.length); cost=d.length*(1+.55*max(0,.15-up))+(.0 if i>=trunk else .12)
            if best is None or cost<best[0]: best=(cost,i)
        i=best[1]; a=N[i]; L=(p-a).length; st=max(2,int(L/.38)); q=i
        for j in range(1,st+1): f=j/st; b=a.lerp(p,f)+V((0,0,.16*L*math.sin(f*math.pi)))+V((rn.uniform(-1,1),rn.uniform(-1,1),rn.uniform(-.6,.6)))*(.07*L*(1-f)); q=node(b,q)
        tips.append(q)
    w=[0.0]*len(N)
    for q in tips: w[q]+=1
    for i in range(len(N)-1,-1,-1):
        if par[i]>=0: w[par[i]]+=max(w[i],.3)
    W=w[1]; rad=[max(.022,k['tr']*(v/W)**.42) for v in w]
    vs=[];fs=[]; kids={}
    for i,q in enumerate(par): kids.setdefault(q,[]).append(i)
    def chain(i,st):   # いちばん太い子へ続け、ほかは新しい枝にする
        ps=[N[st]] if st>=0 else []; rs=[min(rad[st],rad[i]*1.25)] if st>=0 else []
        while True:
            ps.append(N[i]); rs.append(rad[i]); c=sorted(kids.get(i,[]),key=lambda q:-w[q])
            for q in c[1:]: chain(q,i)
            if not c: break
            i=c[0]
        if len(ps)>1:
            if st<0:
                f=[1.75,1.12]; rs[0]*=f[0]; ps.insert(1,ps[0].lerp(ps[1],.35)); rs.insert(1,rad[0]*1.12)
            limb(vs,fs,[o+p*s for p in ps],[r*s for r in rs],10 if rs[0]>.12 else 5,rn if st<0 else None)
    chain(0,-1)
    for q in range(6): a=q*1.047+rn.uniform(-.3,.3); R=k['tr']; limb(vs,fs,[o+V((0,0,.55*R*2.2*s)),o+V((math.cos(a)*R*1.35*s,math.sin(a)*R*1.35*s,.16*s)),o+V((math.cos(a)*R*2.7*s,math.sin(a)*R*2.7*s,-.07*s))],[R*.5*s,R*.36*s,.03*s],6)
    obj('trunk',vs,fs,bark(),smooth=True)
    # 葉：房ごとに、上はこんもり、ふちは外へたれる
    vs=[];fs=[];cs=[];ns=[]
    for c,r in pads:
        out=V(((c.x-cen.x)/k['rx'],(c.y-cen.y)/k['rx'],(c.z-cen.z)/k['rz'])); depth=min(1,out.length); od=out.normalized() if out.length>.05 else V((0,0,1)); sh=rn.uniform(-.09,.09); o2=V((rn.uniform(0,50),)*3); pn=(od*.55+V((0,0,.85))).normalized(); u=pn.orthogonal().normalized(); v=pn.cross(u)
        for i in range(int(520*(r/.6)**2)):
            zz=rn.uniform(-.30,1); a=rn.uniform(0,6.283); q=math.sqrt(1-zz*zz); d=u*(math.cos(a)*q)+v*(math.sin(a)*q)+pn*zz; b=noise.noise(d*2.2+o2); rr=r*(1+.55*b)*(rn.uniform(.80,1.05) if rn.random()<.93 else rn.uniform(1.05,1.32))
            p=c+(u*(math.cos(a)*q)+v*(math.sin(a)*q))*rr*1.08+pn*(zz*rr*k['flat'])-V((0,0,.16*r*q*q))
            nn=(d*.9+V((rn.gauss(0,.34),rn.gauss(0,.34),rn.gauss(0,.34)))).normalized(); e=nn.cross(V((0,0,1))); e=e.normalized() if e.length>.05 else V((1,0,0)); g=nn.cross(e); an=rn.uniform(-1.1,1.1)+1.57; e,g=e*math.cos(an)+g*math.sin(an),g*math.cos(an)-e*math.sin(an)
            l=.066*rn.uniform(.75,1.3)*(1.12 if kind=='oak' else 1); wd=l*.55; bs=len(vs); P_=lambda t:tuple(o+t*s); fold=nn*(-l*.18)
            vs+=[P_(p-e*l),P_(p-e*l*.1+g*wd+fold),P_(p+e*l+fold*1.4),P_(p-e*l*.1-g*wd+fold)]; fs.append((bs,bs+3,bs+2,bs+1))
            lt=max(0,min(1,d.dot(V((-.45,-.35,.82)))*.5+.5)); kk=-.16+.78*lt**1.7+.22*b+sh+.12*depth+.10*od.z+rn.uniform(-.075,.075); cs+=[kk-.05,kk,kk+.09,kk]; n=(d*1.0+od*.22).normalized(); ns+=[tuple(n)]*4
    PL=[((.006,.020,.006),(.050,.128,.022),(.30,.43,.075)),((.009,.024,.006),(.080,.152,.022),(.40,.48,.09))][k['pal']]
    obj('leaf',vs,fs,leafmat('b3%d'%k['pal'],*PL,trans=.22),[max(0,min(1,c)) for c in cs],ns)
