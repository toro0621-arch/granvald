"""アップ用の質感：塗装のはげ・傷・パネルの継ぎ目・すみの汚れ・雨だれ・映りこみ"""
import bpy,math
import mech
from mathutils import Vector as V
D=bpy.data; C=bpy.context; _mat=mech.mat
KIND={**{k:'paint' for k in('z_blue','z_light','z_dark','z_drk2','z_helm','z_helm2','z_ant')},'c_black':'paint','c_blk2':'paint','c_deep':'paint','gold':'gold','silver':'blade','steel':'bare','joint':'joint','gun':'joint'}
GAIN=1.
WORN={}
def worn_hd(name,col,chip=(.03,.027,.025),amt=.60,rough=.55,metal=.2,edge=.5): WORN[name]=(chip,metal); return mat_hd(name,col)
def mat_hd(name,col,rough=.45,metal=.35,emit=0,edge=.55,grime=.25):
    if name in mech.MATS: return mech.MATS[name]
    k='worn' if name in WORN else KIND.get(name)
    if emit or not k: return _mat(name,col,rough,metal,emit,edge,grime)
    m=D.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']
    def nd(t,**kw):
        n=N.new('ShaderNode'+t)
        for a,v in kw.items(): setattr(n,a,v)
        return n
    def M(op,a,b_=None,clamp=False):
        n=nd('Math',operation=op,use_clamp=clamp)
        for i,x in enumerate((a,b_)):
            if x is None: continue
            if hasattr(x,'links'): L.new(x,n.inputs[i])
            else: n.inputs[i].default_value=x
        return n.outputs[0]
    def ss(x,a,b_,o0=0.,o1=1.): n=nd('MapRange',interpolation_type='SMOOTHSTEP'); L.new(x,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=b_; n.inputs[3].default_value=o0; n.inputs[4].default_value=o1; return n.outputs[0]
    def mix(f,a,b_,bl='MIX'):
        n=nd('Mix',data_type='RGBA',blend_type=bl)
        for i,x in ((0,f),(6,a),(7,b_)):
            if hasattr(x,'links'): L.new(x,n.inputs[i])
            else: n.inputs[i].default_value=x if i==0 else (*x,1)
        return n.outputs[2]
    tc=nd('TexCoord'); P=tc.outputs['Object']; geo=nd('NewGeometry')
    def noise(sc,det=5,ro=.6,st=None,dist=0):
        n=nd('TexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=ro; n.inputs['Distortion'].default_value=dist; src=P
        if st: q=nd('Mapping'); q.inputs['Scale'].default_value=st[:3]; q.inputs['Rotation'].default_value=st[3] if len(st)>3 else (0,0,0); L.new(P,q.inputs[0]); src=q.outputs[0]
        L.new(src,n.inputs['Vector']); return n.outputs[0]
    bv=nd('Bevel',samples=6); bv.inputs['Radius'].default_value=.035; dot=nd('VectorMath',operation='DOT_PRODUCT'); L.new(geo.outputs['Normal'],dot.inputs[0]); L.new(bv.outputs[0],dot.inputs[1]); ed=ss(dot.outputs['Value'],.99,.86)
    ao=nd('AmbientOcclusion',samples=6); ao.inputs['Distance'].default_value=.45; cav=ss(ao.outputs['AO'],.80,.25)
    big=noise(.9,4); mid=noise(5.5,6,.65); fine=noise(26,4,.7); drip=noise(3.2,6,.65,(3.2,3.2,.35)); sc1=noise(5,3,.5,(26,1.1,1.1,(.3,.5,.9))); sc2=noise(5,3,.5,(1.2,24,1.2,(.8,.2,-.5)))
    # パネルの継ぎ目（面の向きに合わせて貼る）
    sn=nd('SeparateXYZ'); L.new(tc.outputs['Normal'],sn.inputs[0]); an=[M('ABSOLUTE',sn.outputs[i]) for i in range(3)]; sp=nd('SeparateXYZ'); L.new(P,sp.inputs[0]); x,y,z=sp.outputs
    isx=M('GREATER_THAN',an[0],M('MAXIMUM',an[1],an[2])); isz=M('GREATER_THAN',an[2],M('MAXIMUM',an[0],an[1]))
    u=M('ADD',M('MULTIPLY',y,isx),M('MULTIPLY',x,M('SUBTRACT',1.,isx))); v_=M('ADD',M('MULTIPLY',y,isz),M('MULTIPLY',z,M('SUBTRACT',1.,isz))); cb=nd('CombineXYZ'); L.new(u,cb.inputs[0]); L.new(v_,cb.inputs[1])
    bw=nd('Bevel',samples=16); bw.inputs['Radius'].default_value=.17; dw=nd('VectorMath',operation='DOT_PRODUCT'); L.new(geo.outputs['Normal'],dw.inputs[0]); L.new(bw.outputs[0],dw.inputs[1]); q=dw.outputs['Value']
    line=M('MULTIPLY',ss(q,.9995,.997),ss(q,.982,.990))
    w1=M('ADD',ed,M('ADD',M('MULTIPLY',M('SUBTRACT',mid,.5),1.5),M('MULTIPLY',M('SUBTRACT',fine,.5),.55)))
    scr=M('MAXIMUM',ss(sc1,.735,.755),ss(sc2,.745,.765)); up=ss(sn.outputs[2],-.2,1.)
    H=None
    if k=='paint':
        c0=[col[0]*1.05,col[1]*1.2,col[2]*1.5]; c1=[col[0]*1.75+.004,col[1]*2.0+.006,col[2]*2.45+.012]
        lt=name[0]=='z' and col[2]>.2
        if name[0]=='z': c0,c1=([col[0]*.95,col[1]*1.05,col[2]*1.15],[col[0]*1.25,col[1]*1.42,col[2]*1.6]) if lt else ([q*1.0 for q in col],[q*1.55+.004 for q in col])
        c0,c1=[q*GAIN for q in c0],[q*GAIN for q in c1]
        base=mix(ss(big,.35,.68),c0,c1); base=mix(M('MULTIPLY',up,.16),base,(.12,.16,.25))
        base=mix(M('MULTIPLY',ss(drip,.56,.76),.35 if not lt else .42),base,(.018,.020,.027) if not lt else (.075,.062,.052)); base=mix(M('MULTIPLY',cav,.8),base,(.008,.009,.013) if not lt else (.030,.032,.040)); base=mix(M('MULTIPLY',line,.0),base,(.004,.004,.006))
        chip=ss(w1,.80,.90); prime=ss(w1,.52,.72); base=mix(M('MULTIPLY',prime,.75),base,(.20,.215,.25) if not lt else tuple(min(1,q*1.75) for q in col)); base=mix(chip,base,(.52,.54,.58)); base=mix(M('MULTIPLY',scr,.55),base,(.30,.32,.36))
        me=M('ADD',M('MULTIPLY',chip,.75),.25,True); ro=M('ADD',M('MULTIPLY',mid,.28),.26); ro=M('ADD',ro,M('MULTIPLY',cav,.3),True); H=(chip,.2,scr,.15)
        b.inputs['Coat Weight'].default_value=.22; b.inputs['Coat Roughness'].default_value=.22
    elif k=='worn':      # 塗装がぼろぼろにはげた鉄板：下地・さび・地金の順に見える
        ch,mt=WORN[name]; g_=1+(GAIN-1)*.45; c0=[min(1,q*.62*g_) for q in col]; c1=[min(1,q*.92*g_) for q in col]
        base=mix(ss(big,.32,.68),c0,c1); dust=noise(2.1,6,.7); base=mix(M('MULTIPLY',ss(dust,.54,.76),.30),base,tuple(q*.5 for q in col))
        base=mix(M('MULTIPLY',ss(drip,.53,.72),.62),base,(.10,.042,.014)); base=mix(M('MULTIPLY',ss(noise(1.3,7,.75),.55,.78),.45),base,(.05,.032,.018))
        pat=noise(3.4,7,.72,None,.4); w2=M('ADD',M('MULTIPLY',ed,.62),M('ADD',M('MULTIPLY',M('SUBTRACT',pat,.5),2.0),M('MULTIPLY',M('SUBTRACT',fine,.5),.4)))
        base=mix(ss(w2,.17,.21),base,(.115,.050,.022)); base=mix(ss(w2,.215,.26),base,tuple(ch)); bare=ss(w1,.74,.86); base=mix(bare,base,(.40,.40,.41)); base=mix(M('MULTIPLY',scr,.5),base,(.34,.33,.32))
        me=M('ADD',M('MULTIPLY',bare,.7),mt*.6,True); ro=M('ADD',M('MULTIPLY',mid,.3),.38,True); H=(ss(w2,.17,.21),.32,scr,.15)
    elif k=='gold':
        base=mix(ss(big,.3,.7),*(((.80,.46,.10),(1.,.68,.22)) if GAIN==1 else ((.98,.58,.12),(1.,.74,.24)))); base=mix(M('MULTIPLY',ss(mid,.56,.74),.35),base,(.42,.20,.05)); base=mix(M('MULTIPLY',cav,.8),base,(.12,.055,.015)); base=mix(M('MULTIPLY',ss(w1,.62,.78),.7),base,(1.,.80,.42)); base=mix(M('MULTIPLY',scr,.5),base,(.95,.72,.36)); me=.85 if GAIN==1 else .5; ro=M('ADD',M('MULTIPLY',mid,.30),.20,True); H=(fine,.05,mid,.05)
    elif k=='blade':
        gr=noise(1.2,2,.5,(1.5,1.5,.6)); base=mix(gr,(.64,.67,.72),(.76,.79,.84)); base=mix(M('MULTIPLY',ss(mid,.62,.78),.15),base,(.35,.35,.37)); me=1.; ro=M('ADD',M('MULTIPLY',gr,.16),.20,True); H=(gr,.0,scr,.04)
    elif k=='bare':
        base=mix(mid,(.24,.25,.27),(.52,.53,.55)); base=mix(M('MULTIPLY',cav,.8),base,(.03,.025,.02)); me=.9; ro=M('ADD',M('MULTIPLY',mid,.3),.24,True); H=(fine,.06,scr,.06)
    else:
        base=mix(mid,(.020,.021,.024),(.062,.064,.070)); base=mix(M('MULTIPLY',ss(w1,.60,.76),.65),base,(.26,.27,.29)); base=mix(M('MULTIPLY',ss(drip,.55,.72),.45),base,(.055,.032,.016)); base=mix(M('MULTIPLY',cav,.85),base,(.006,.005,.005)); me=.65; ro=M('ADD',M('MULTIPLY',mid,.35),.28,True); H=(fine,.08,scr,.08)
    L.new(base,b.inputs['Base Color'])
    for x_,n_ in ((me,'Metallic'),(ro,'Roughness')): L.new(x_,b.inputs[n_]) if hasattr(x_,'links') else setattr(b.inputs[n_],'default_value',x_)
    h=M('SUBTRACT',M('MULTIPLY',fine,.05),M('ADD',M('MULTIPLY',H[0],H[1]),M('MULTIPLY',H[2],H[3]))); bp=nd('Bump'); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=.035; L.new(h,bp.inputs['Height']); L.new(bv.outputs[0],bp.inputs['Normal']); L.new(bp.outputs[0],b.inputs['Normal']); L.new(bp.outputs[0],b.inputs['Coat Normal'])
    mech.MATS[name]=m; return m
def decal_hd():
    if 'eagle' in mech.MATS: return mech.MATS['eagle']
    m=_dec(); nt=m.node_tree; N=nt.nodes; L=nt.links; b=N['Principled BSDF']; t=[n for n in N if n.type=='TEX_IMAGE'][0]; t.interpolation='Cubic'; tc=N.new('ShaderNodeTexCoord'); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=9; z.inputs['Detail'].default_value=7; z.inputs['Roughness'].default_value=.7; L.new(tc.outputs['Object'],z.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.60; r.inputs[2].default_value=.64; r.inputs[3].default_value=1; r.inputs[4].default_value=.12; L.new(z.outputs[0],r.inputs[0])
    a=N.new('ShaderNodeMapRange'); a.interpolation_type='SMOOTHSTEP'; a.inputs[1].default_value=.35; a.inputs[2].default_value=.65; L.new(t.outputs[1],a.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(a.outputs[0],mu.inputs[0]); L.new(r.outputs[0],mu.inputs[1]); L.new(mu.outputs[0],b.inputs['Alpha'])
    c=N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].color=(.70,.38,.07,1); c.color_ramp.elements[1].color=(1.,.66,.18,1); c.color_ramp.elements[0].position=.35; c.color_ramp.elements[1].position=.62; L.new(z.outputs[0],c.inputs[0]); L.new(c.outputs[0],b.inputs['Base Color']); b.inputs['Metallic'].default_value=.85; b.inputs['Roughness'].default_value=.34; return m
_dec=mech.decal_mat
def on(): mech.worn=worn_hd; mech.mat=mat_hd; mech.decal_mat=decal_hd
def lights(line=1.):
    """金属に映りこむもの：明るい空・暗い森・地面と、大きな面の光"""
    s=C.scene
    for o in list(D.objects):
        if o.type=='LIGHT' and o.name[:3]!='cab': D.objects.remove(o)
    w=s.world; nt=w.node_tree; N=nt.nodes; L=nt.links; bg=N['Background']; tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0]); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=7; nz.inputs['Detail'].default_value=5; L.new(tc.outputs['Generated'],nz.inputs['Vector']); ad=N.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.22; L.new(nz.outputs[0],ad.inputs[0]); L.new(sp.outputs[2],ad.inputs[2]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.9; mr.inputs[2].default_value=1.1; L.new(ad.outputs[0],mr.inputs[0]); r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].position=0; e[0].color=(.07,.085,.09,1); e[1].position=1; e[1].color=(.22,.36,.66,1)
    for p,c in ((.46,(.12,.15,.15,1)),(.50,(.018,.030,.014,1)),(.60,(.03,.05,.025,1)),(.64,(1.,1.,.96,1)),(.72,(.62,.74,.92,1))): k=e.new(p); k.color=c
    L.new(mr.outputs[0],r.inputs[0]); L.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.25
    def area(loc,to,sz,en,col):
        l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=sz; l.energy=en; l.color=col; o=D.objects.new('a',l); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler()
    area((-9,-9,17),(0,0,7),(5,8),3600,(1,.97,.93)); area((12,-4,10),(0,0,7),(3,10),1900,(.62,.78,1)); area((7,11,15),(0,0,8),(6,6),3000,(.72,.86,1)); area((-10,8,9),(0,0,7),(2,9),1100,(1,.86,.70))
    for o in D.objects:
        for md in o.modifiers:
            if md.type=='SOLIDIFY': md.thickness*=line
