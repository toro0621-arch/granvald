"""全マップの直しと改良： fmapw.py → fmap6.py（第2〜8話、設定は eps6/）、e4w.py → e6.py（第1話）"""
import re
def go(src,dst,one):
    s=open(src).read()
    def r(a,b,c=1):
        nonlocal s; assert s.count(a)>=1,(dst,a[:90]); s=s.replace(a,b) if c==0 else s.replace(a,b,c)
    if not one: r("/home/claude/proto/eps/e{EP}.py","/home/claude/proto/eps6/e{EP}.py")
    # 草の色：広いむら（しっとりした緑〜かわいた黄緑）
    r("old=bs.inputs['Base Color'].links[0].from_socket\n","""old=bs.inputs['Base Color'].links[0].from_socket
_g=N.new('ShaderNodeNewGeometry')
for sc_,d_,lo_,hi_,c0_,c1_ in((.022,3,.36,.66,(.70,.86,.66,1),(1.22,1.10,.80,1)),(.085,5,.34,.68,(.84,.94,.86,1),(1.10,1.04,.92,1))):
    q_=N.new('ShaderNodeTexNoise'); q_.inputs['Scale'].default_value=sc_; q_.inputs['Detail'].default_value=d_; L.new(_g.outputs['Position'],q_.inputs['Vector']); w_=N.new('ShaderNodeValToRGB'); w_.color_ramp.elements[0].position=lo_; w_.color_ramp.elements[1].position=hi_; w_.color_ramp.elements[0].color=c0_; w_.color_ramp.elements[1].color=c1_; L.new(q_.outputs[0],w_.inputs[0]); m_=N.new('ShaderNodeMix'); m_.data_type='RGBA'; m_.blend_type='MULTIPLY'; m_.inputs[0].default_value=1; L.new(old,m_.inputs[6]); L.new(w_.outputs[0],m_.inputs[7]); old=m_.outputs[2]
""")
    # 家のまわりの踏み固めた土と、道までの小道、麦畑のあぜ
    i=s.index("def road(x,y):     # "); 
    if one: i=s.index("def road(x,y):     # 街道")
    s=s[:i]+s[i:].replace("def road(x,y):","def road0_(x,y):",1)
    j=s.index("def field(x,y):") if one and s.index("def field(x,y):")>i else s.index("def kind(x,y):",i)
    H="[h for h in((6,9),(13,9),(9,10),(4,11),(15,11),(6,13),(9,14),(14,13),(5,16),(12,15))]" if one else "(([] if EP=='8' else list(globals().get('HS',[])))+list(globals().get('HO',[])))"
    helper="""
APR_="""+H+"""; FP_=[]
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
"""
    s=s[:j]+"@@H@@"+s[j:] if not one else s
    if one:      # field のあとに入れる
        k=s.index("    return best if best>2 else",s.index("def field(x,y):")); k=s.index("\n",k)+1; s=s[:k]+"@@H@@"+s[k:]
    s=s.replace("@@H@@",helper+"\n",1)
    r("(field(px,py)+.16)/.34","(field(px,py)-.02)/.24")
    # 木：道と畑をよける。岩山：足もとが浮かないように、まわりのいちばん低い所まで下げる
    r("def plant(k,x,y,z,s):\n","""def plant(k,x,y,z,s):
    if not rclear(x,y) or NOPL(x,y): return
""")
    r("def rock(x,y,z,s):","def NOPL(x,y):\n    a,b=cellof(x,y); f=globals().get('NOTREE'); return bool(f and f(a,NY-1-b))\ndef rock(x,y,z,s):")
    i=s.index("def crag(x,y,z,w,h):"); j=s.index("\n",s.index("\n",i)+1); base="Hf(x,y)-.55" if one else "z-.1"
    s=s[:i]+"""def crag(x,y,z,w,h):
    z0="""+base+"""; lo=min(Hf(x+math.cos(a*.785)*w*k,y+math.sin(a*.785)*w*k) for a in range(8) for k in(.55,.95)); zb=min(z0,lo-.45); h=h+(z0-zb)*.9
    o=D.objects.new('plant',Z.choice(CR)); C.scene.collection.objects.link(o); o.location=(x,y,zb); o.scale=(w,w,h); o.rotation_euler=(0,0,Z.uniform(0,6.28)); return [o.name]"""+s[j:]
    # 地面のつぎ目のすき間をふさぐ：少し下に、もう1枚の粗い地面
    i=s.index("print('地面',len(vs),flush=True)")
    s=s[:i]+"""print('地面',len(vs),flush=True)
v2_=[];f2_=[]
for (i,j) in hs:
    if HARD and ty[i,j] in 'WRQ': continue
    for a_ in range(4):
        for b_ in range(4):
            k=len(v2_)
            for da,db in((0,0),(1,0),(1,1),(0,1)): px,py=wpos(i-.5+(a_+da)/4,j-.5+(b_+db)/4); v2_.append((px,py,Hf(px,py)-.09-(0 if HARD or wet_(px,py)<.02 else 1.2)))
            f2_.append((k,k+1,k+2,k+3))
o2_=mesh('under',v2_,f2_,GRASS); del v2_,f2_
"""+s[i+len("print('地面',len(vs),flush=True)"):].lstrip('; ')
    # 野の花・背の高い草、麦の束、焼けた家のまわりのこげ跡
    k="import time; t0=time.time(); print('built'"
    r(k,"""zf=random.Random(77)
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
"""+k)
    if one:
        i=s.index("exec(v3)\n"); s=s[:i]+"""_me={}
def inst(p,x,y,z,ang,sc=1):
    if id(p) not in _me:
        L_=[]
        for m,(v,f,cs) in p.b.items(): o=obj('house',v,f,RF.get(m) or VM[m],cs); L_.append(o.data); D.objects.remove(o)
        _me[id(p)]=(p,L_)
    nm=[]
    for me in _me[id(p)][1]: o=D.objects.new('house',me); C.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(ang)); o.scale=(sc,)*3; nm.append(o.name)
    return nm
"""+s[i:]
        s=s.replace("HARD","HARD") 
    # 小道：家から近い道へ。wpos などがそろったあとで決める
    r("GRASS,True)","GRASS,True)",1)
    i=s.index("wetv=[]; "); s=s[:i]+"for h_ in APR_:\n    p_=_near(h_)\n    if p_: FP_.append((h_,p_))\nprint('小道',len(FP_),flush=True)\n"+s[i:]
    BUR="[(13,9),(14,13)]" if one else "[]"
    s=s.replace("wetv=[]; ","BURN_="+BUR+"\ndef burn_(x,y):\n    if not BURN_: return 0\n    a,b=cellof(x,y); return max(0,min(1,max((.95+.25*noise.noise((x*.5,y*.5,9))-math.hypot(a-p,NY-1-b-q))/.45 for p,q in BURN_)))\nwetv=[]; ",1)
    s=re.sub(r"wetv\.append\((.+?)\); vi\[k\]=len\(vs\)",lambda m:"wetv.append(max(burn_(px,py),"+m.group(1)+")); vi[k]=len(vs)",s,count=1)
    if not one:
        r("nearroad(i,NY-1-j) else 8","(nearroad(i,NY-1-j) and not(EP=='8' and i<0)) else 8"); r("FLD=list(globals().get('WO',[]))","FLD=list(globals().get('WO',[])) if EP in '1347' else []")
    # 煙突の煙（ページで薄い白い煙を出す所）
    s=s.replace("smoke=SMOKE)","smoke=SMOKE,chim=CHIM)"); r("RK=[]","CHIM=[]\nRK=[]")
    r("flowers(); stooks()\n","flowers(); stooks()\nfor q_,h_ in enumerate(APR_):\n    if q_%3!=1 and h_ not in BURN_: x_,y_=wpos(h_[0],NY-1-h_[1]); CHIM.append([round(x_+.9,2),round(y_+.5,2),round(Hf(x_,y_)+4.9,2)])\n")
    if one: r("(24,26,-6,-4),","")
    if not one: r("for z in(-.02,-1.2,-4)","for z in((-.02 if t=='Y' else -.34),-1.2,-4)")
    import re as _r
    a="sm_(WL-v[2],.0,.22)"; assert a in s; s=s.replace(a,"(sm_(WL-v[2],.0,.22) if wet_(v[0],v[1])>.02 else 0)")
    i=s.index("if len(sys.argv)>5 and sys.argv[5]=='wm':")
    s=s[:i]+'''if len(sys.argv)>5 and sys.argv[5]=='flm':
    ms=[]
    for c_ in((0,0,0,1),(1,1,1,1)): m=D.materials.new('fm'); m.use_nodes=True; q=m.node_tree; q.nodes.clear(); o=q.nodes.new('ShaderNodeOutputMaterial'); e=q.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=c_; q.links.new(e.outputs[0],o.inputs[0]); ms.append(m)
    for o in D.objects:
        if o.type=='MESH' and o.data.materials: o.data.materials[0]=ms[o.name in FLO_]
    s_=C.scene; s_.cycles.samples=4; s_.cycles.use_denoising=False; s_.view_settings.view_transform='Raw'; s_.cycles.max_bounces=0; s_.render.filepath=out; bpy.ops.render.render(write_still=True); print('done flm'); sys.exit()
'''+s[i:]
    open(dst,'w').write(s); print(dst,len(s))
go('fmapw.py','fmap6.py',False); go('e4w.py','e6.py',True)
