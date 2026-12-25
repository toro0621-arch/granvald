"""リアルな水：fmap5.py → fmapw.py（第3話の川・第8話の運河）、e4.py → e4w.py（第1話の湖）。
止まった絵には底の石・深さの色・映りこみだけを描き、流れ・光の網・白波はページ（WebGL）で動かす。
水の地図は最後の引数に wm：R=水、G=深さ、B=浅瀬"""
FIELD='''def fld(f,sg):     # マスの印を、なめらかな 0〜1 の面にする
    a=np.zeros((NG,NG)); 
    for (i,j),t in ty.items(): a[i-I0,j-J0]=1. if f(i,j,t) else 0.
    a=_bl(np.repeat(np.repeat(a,QN,0),QN,1),QN*sg)
    def g(x,y):
        a_,b=cellof(x,y); p=int(max(0,min(NG*QN-1,(a_+.5-I0)*QN))); q=int(max(0,min(NG*QN-1,(b+.5-J0)*QN))); return float(a[p,q])
    return g
HARD=False; FLOW=False; WK='lake'; wet_=fld(lambda i,j,t:t=='W',.9); ford_=lambda x,y:0.; WC_=[c for c,t in ty.items() if t=='W']
'''
ROCKS='''if not HARD:      # 川底・湖の底の石
    zb=random.Random(5); keep=Z.getstate()
    for (i,j),t in list(ty.items()):
        if t not in 'WR' : continue
        for _ in range(8):
            x,y=loc(i,j,zb.uniform(-.5,.5),zb.uniform(-.5,.5)); h=Hf(x,y)
            if h<WL-.15: rock(x,y,h-.05,min(zb.uniform(.16,.34)*(1+1.6*(zb.random()<.22)),(WL-h)*.8))
    Z.setstate(keep)
'''
BODY=r'''# 濡れた砂：水ぎわの地面を暗く
r("vi[k]=len(vs); vs.append((px,py,h-","wetv.append(0 if HARD else (1-sm_(h+.10*noise.noise((px*.9,py*.9,19)),WL+.10,WL+.40))*min(1,wet_(px,py)*4)*(.30+.70*sm_(h,WL-.45,WL-.05))); vi[k]=len(vs); vs.append((px,py,h-")
r("gq=5 if smp<8 else 14;","wetv=[]; gq=5 if smp<8 else 14;")
r("print('地面',len(vs),flush=True)","a2_=o.data.color_attributes.new('w','FLOAT_COLOR','POINT'); a2_.data.foreach_set('color',[q for c,v in zip(wetv,vs) for q in(c,0 if HARD else sm_(WL-v[2],.0,.22),0,1)]); print('地面',len(vs),flush=True)")
r("o=mesh('land',vs,fs,GRASS,True)","""nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; o_=bs.inputs['Base Color'].links[0].from_socket; aw=N.new('ShaderNodeVertexColor'); aw.layer_name='w'; aws=N.new('ShaderNodeSeparateColor'); L.new(aw.outputs[0],aws.inputs[0]); mw=N.new('ShaderNodeMix'); mw.data_type='RGBA'; mw.blend_type='MULTIPLY'; L.new(aws.outputs[0],mw.inputs[0]); L.new(o_,mw.inputs[6]); mw.inputs[7].default_value=(.36,.34,.32,1); 
def bed_(sc_,lo,hi,sd):
    p=N.new('ShaderNodeNewGeometry'); q=N.new('ShaderNodeMapping'); q.inputs['Location'].default_value=(sd,sd,0); q.inputs['Scale'].default_value=(1,1,0); L.new(p.outputs['Position'],q.inputs[0]); v1=N.new('ShaderNodeTexVoronoi'); v1.inputs['Scale'].default_value=sc_; L.new(q.outputs[0],v1.inputs['Vector']); v2=N.new('ShaderNodeTexVoronoi'); v2.feature='DISTANCE_TO_EDGE'; v2.inputs['Scale'].default_value=sc_; L.new(q.outputs[0],v2.inputs['Vector']); e=N.new('ShaderNodeSeparateColor'); L.new(v1.outputs['Color'],e.inputs[0]); c=N.new('ShaderNodeValToRGB'); W_=c.color_ramp.elements; W_[0].color=(*lo,1); W_[1].color=(*hi,1); x=W_.new(.5); x.color=(.29,.25,.19,1); L.new(e.outputs[0],c.inputs[0]); m=N.new('ShaderNodeMapRange'); m.interpolation_type='SMOOTHSTEP'; m.inputs[1].default_value=.50; m.inputs[2].default_value=.38; L.new(v1.outputs['Distance'],m.inputs[0]); w=N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=sc_*2.2; L.new(q.outputs[0],w.inputs['Vector']); ad=N.new('ShaderNodeMix'); ad.data_type='VECTOR'; ad.inputs[0].default_value=.10; L.new(q.outputs[0],ad.inputs[4]); L.new(w.outputs[1],ad.inputs[5]); L.new(ad.outputs[1],v1.inputs['Vector']); sd_=N.new('ShaderNodeMapRange'); sd_.inputs[1].default_value=.02; sd_.inputs[2].default_value=.48; sd_.inputs[3].default_value=1.22; sd_.inputs[4].default_value=.55; L.new(v1.outputs['Distance'],sd_.inputs[0]); sv=N.new('ShaderNodeVectorMath'); sv.operation='SCALE'; L.new(c.outputs[0],sv.inputs[0]); L.new(sd_.outputs[0],sv.inputs['Scale']); return sv.outputs[0],m.outputs[0],e.outputs[1]
c_a,m_a,k_a=bed_(.80,(.10,.105,.115),(.46,.44,.40),3.); c_b,m_b,k_b=bed_(1.9,(.15,.14,.125),(.40,.36,.30),9.)
def gt(a,t): q=N.new('ShaderNodeMath'); q.operation='GREATER_THAN'; L.new(a,q.inputs[0]); q.inputs[1].default_value=t; return q.outputs[0]
def ml(a,b): q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; L.new(a,q.inputs[0]); L.new(b,q.inputs[1]); return q.outputs[0]
sm1=mixn(m_b,(.175,.145,.10,1),c_b); big=mixn(ml(m_a,gt(k_a,.45)),(.1,.1,.1,1),c_a); q=big.node; L.new(sm1,q.inputs[6]); fin=mixn(aws.outputs[1],(0,0,0,1),big); L.new(mw.outputs[2],fin.node.inputs[6]); L.new(fin,bs.inputs['Base Color']); rg=N.new('ShaderNodeMapRange'); rg.inputs[3].default_value=.95; rg.inputs[4].default_value=.30; L.new(aws.outputs[0],rg.inputs[0]); L.new(rg.outputs[0],bs.inputs['Roughness'])
o=mesh('land',vs,fs,GRASS,True)""")
a_,b2=("if WC_ and not HARD:","for (i,j),t in ty.items():      # 石の岸") if EP1==0 else ("mesh('water',[(-300","\n")
i=s.index(a_); j=s.index(b2,i)
s=s[:i]+"""if WC_:      # 深さのある水：浅い所は底が透け、深い所は濃い。岸に細い波、川は流れの向きにさざ波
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
"""+s[j:]

if EP1==0: r("    if HARD and t in 'WRQ':","    if 0:")
r("if len(sys.argv)>5:","""if len(sys.argv)>5 and sys.argv[5]=='wm':
    def em_(n,wt): 
        m=D.materials.new(n); m.use_nodes=True; q=m.node_tree; q.nodes.clear(); o=q.nodes.new('ShaderNodeOutputMaterial'); e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(0,0,0,1); q.links.new(e.outputs[0],o.inputs[0])
        if wt: v=q.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; sp_=q.nodes.new('ShaderNodeSeparateColor'); cb=q.nodes.new('ShaderNodeCombineColor'); q.links.new(v.outputs[0],sp_.inputs[0]); q.links.new(sp_.outputs[2],cb.inputs[0]); q.links.new(sp_.outputs[0],cb.inputs[1]); q.links.new(sp_.outputs[1],cb.inputs[2]); q.links.new(cb.outputs[0],e.inputs[0])
        return m
    bk,wt=em_('bk',0),em_('wt',1)
    for o in list(D.objects):
        if o.type=='MESH' and o.data.materials: o.data.materials[0]=wt if o.name.startswith('water') else bk
    s_=C.scene; s_.cycles.samples=8; s_.cycles.use_denoising=False; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0; s_.render.film_transparent=True; s_.render.filepath=out; bpy.ops.render.render(write_still=True); print('done wm')
elif len(sys.argv)>5:""")
# 試し描き：CROP=x0,y0,x1,y1（0〜1、上から）で、その部分だけ
r("    C.scene.render.filepath=out; bpy.ops.render.render(write_still=True); print('done'","""    import os
    if os.environ.get('CROP'): a_=[float(v) for v in os.environ['CROP'].split(',')]; r_=C.scene.render; r_.use_border=True; r_.use_crop_to_border=True; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=a_[0],a_[2],1-a_[3],1-a_[1]
    C.scene.render.filepath=out; bpy.ops.render.render(write_still=True); print('done'""")
'''
for EP1 in(0,1):
    s=open('/home/claude/proto/'+('e4.py' if EP1 else 'fmap5.py')).read()
    def r(a,b,n=1):
        global s; assert a in s,(EP1,a[:90]); s=s.replace(a,b,n)
    if EP1: r("# ---- 地面 ----",FIELD+"# ---- 地面 ----")
    else:
        r("HARD=EP=='8';","HARD=EP=='8'; FLOW=EP in '38'; WK='canal' if HARD else 'river';")
        r("h=h*(1-c)+min(h,-1.25)*c","f_=ford_(x,y); h=h*(1-c)+min(h,-2.1*(1-f_)-.95*f_+.18*noise.noise((x*.5,y*.5,61)))*c")
        r("c=max(0,min(1,(c-.30)/.45)); c=c*c*(3-2*c)","c=max(0,min(1,(c-.26)/.62)); c=c**1.25*(2.2-1.2*c) if c<1 else 1")
    exec(BODY)
    r("import time; t0=time.time(); print('built'",ROCKS+"import time; t0=time.time(); print('built'")
    open('/home/claude/proto/'+('e4w.py' if EP1 else 'fmapw.py'),'w').write(s); print('ok',EP1)
