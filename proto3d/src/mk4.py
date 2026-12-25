"""e3.py（段差のある第1話）から、なだらかな1枚の地面にした e4.py を作る"""
s=open('/home/claude/proto/e3.py').read()
def r(a,b,n=1):
    global s; assert a in s,a[:90]; s=s.replace(a,b,n)
# 高さ：段々にせず、なだらかな面にする
r("    h=round(h/.9)*.9\n    if t=='F' and r<.18: h+=.45\n    if t=='M': h+=1.6+(.5 if r<.4 else 0)\n    return round(h,2)","    if t=='M': h+=2.3\n    return h+1.05")
r("    if t=='W': return -.95\n","    if t=='W': return -2.4\n")
r("wv_=1.6*nz_(x,y,.22,41); h=sum(.9 for q_ in (4.2,.3,-4.5,-9) if y+wv_<q_)","wv_=2.4*nz_(x,y,.16,41); h=max(0,min(4.4,(7.5-y-wv_)*.27))")
r("((19.5,14,4.2,1.2),(5.5,25,3.4,1.0),(31,16,5,1.4),(-6,12,4,1.2),(33,0,6,1.3))","((19.8,14,5.4,1.9),(5.8,25,4.6,1.5),(15.5,22,4.2,1.1),(31,16,6,2.0),(-6,12,5,1.6),(33,0,7,1.8))")
r("inside=lambda c:","""import numpy as np
WL=-.62; QN=8; I0,J0=-61,-61; NG=152                      # 水面の高さ、1マスを何等分して持つか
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
def Hf(x,y):       # 地面の高さ。村のまわりだけは、家が傾かないように平らに寄せる
    a,b=cellof(x,y); gy=NY-1-b; vil=max(0,1-max(0,abs(a-9.5)-6)/3)*max(0,1-max(0,abs(gy-12.5)-4)/3)
    n=1.35*noise.noise((x*.036,y*.036,17))+.42*noise.noise((x*.11,y*.11,23))+.10*noise.noise((x*.35,y*.35,29)); return float(Hs(x,y))+n*(1-.8*vil)
for (i,j) in hs: hs[i,j]=Hf(*wpos(i,j))
inside=lambda c:""")
r("def height(x,y): a,b=cellof(x,y); return hs.get((round(a),round(b)))","def height(x,y):\n    a,b=cellof(x,y)\n    if (round(a),round(b)) not in hs: return None\n    h=Hf(x,y); return h if h>WL+.12 else None")
# 地面を1枚の網で作る。色：r=土の道と岸辺、g=石畳、b=岩
i=s.index("# ---- 地面 ----"); j=s.index("# ---- 草の葉 ----")
s=s[:i]+"""# ---- 地面 ----
nt=GRASS.node_tree; N=nt.nodes; L=nt.links; bs=N['Principled BSDF']; o_=bs.inputs['Base Color'].links[0].from_socket
rk=N.new('ShaderNodeTexNoise'); rk.inputs['Scale'].default_value=.42; rk.inputs['Detail'].default_value=8; rk.inputs['Roughness'].default_value=.75; L.new(ps.outputs['Position'],rk.inputs['Vector']); rc=N.new('ShaderNodeValToRGB'); rc.color_ramp.elements[0].position=.36; rc.color_ramp.elements[1].position=.64; rc.color_ramp.elements[0].color=(.075,.070,.072,1); rc.color_ramp.elements[1].color=(.37,.35,.32,1); L.new(rk.outputs[0],rc.inputs[0]); L.new(mixn(sp.outputs[2],o_,rc.outputs[0]),bs.inputs['Base Color'])
gq=5 if smp<8 else 14; vi={}; vs=[]; fs=[]; cs=[]; sm_=lambda v,a,b:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
for (i,j) in hs:
    g=gq if inside((i,j)) or gq<6 else 8
    for a in range(g):
        for b_ in range(g):
            q=[]
            for da,db in((0,0),(1,0),(1,1),(0,1)):
                u=i-.5+(a+da)/g; v=j-.5+(b_+db)/g; k=(round(u*280),round(v*280))
                if k not in vi:
                    px,py=wpos(u,v); h=Hf(px,py); t=kind(px,py); r_,c_=road(px,py) if t in('P','C','H') else (0,0)
                    mr_=0
                    for uu,vv in((.30,0),(-.30,0),(0,.30),(0,-.30),(0,0)): mr_+=(ty.get((round(u+uu),round(v+vv)))=='M')*.2
                    mr_=sm_(mr_+.45*noise.noise((px*.35,py*.35,3)),.45,.75); w_=noise.noise((px*.5,py*.5,12)); sh_=1-sm_(h+.25*w_,WL+.05,WL+.62)
                    vi[k]=len(vs); vs.append((px,py,h-.05*r_+.05*noise.noise((px*.6,py*.6,7))+mr_*.25*noise.noise((px*.7,py*.7,2)))); cs.append((max(r_,sh_),c_*(1-sh_),mr_,1))
                q.append(vi[k])
            fs.append(q)
o=mesh('land',vs,fs,GRASS,True); at_=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); at_.data.foreach_set('color',[q for c in cs for q in c]); print('地面',len(vs),flush=True); del vi,vs,fs,cs
mesh('water',[(-300,-300,WL),(300,-300,WL),(300,420,WL),(-300,420,WL)],[(0,1,2,3)],WATER)
"""+s[j:]
r("o.location=(x,y,z+s*.22); o.scale=(s*Z","o.location=(x,y,Hf(x,y)+s*.14); o.scale=(s*Z")
r("NEW.append(o.name); o.location=(x,y,z);","NEW.append(o.name); o.location=(x,y,Hf(x,y)-.06*s);")
r("o.location=(x,y,z-.1); o.scale=(w,w,h)","o.location=(x,y,Hf(x,y)-.55); o.scale=(w,w,h)")
# 森：マス目に並ばないように、木の位置を大きくばらす
r("x,y=loc(i,j,u+Z.uniform(-.06,.06),v+Z.uniform(-.06,.06)); s*=Z.uniform(.86,1.1)","x,y=loc(i,j,u*1.12+Z.uniform(-.17,.17),v*1.12+Z.uniform(-.17,.17)); s*=Z.uniform(.72,1.18)")
r("x,y=loc(i,j,math.cos(a)*.42,math.sin(a)*.42); n_=track(shrub","d_=Z.uniform(.30,.62); x,y=loc(i,j,math.cos(a)*d_,math.sin(a)*d_); n_=track(shrub")
r("sp=.05 if ins else .55;","sp=.17 if ins else .55;")
r("exec(open('/home/claude/proto/village3.py').read())",r'''v3=open('/home/claude/proto/village3.py').read(); assert v3.count('x,y=loc(i,j,u,v); z=hs[i,j]')==1; 
def v3r(a,b):
    global v3; assert a in v3,a; v3=v3.replace(a,b)
v3r('x,y=loc(i,j,u,v); z=hs[i,j]','x,y=loc(i,j,u,v); z=Hf(x,y)-.03')
v3r("l=Z.uniform(.55,.95); dx=Z.uniform(-.05,.22); k=len(vs)","l=Z.uniform(.55,.95); dx=Z.uniform(-.05,.22); k=len(vs); z=Hf(X,Y)")
v3r("if max(abs(u),abs(w_))>.46: continue","if wedge(x,y,u,w_): continue")
v3r("x,y=loc(i,j,(u*.95 if u else f)+Z.uniform(-.03,.03),(v*.95 if v else f)+Z.uniform(-.03,.03)); l=","x,y=loc(i,j,(u if u else f)+Z.uniform(-.30,.30),(v if v else f)+Z.uniform(-.30,.30)); z_=Hf(x,y)\n            if not -1.15<z_<-.45: continue\n            l=")
v3r("vs+=[(x-.04,y,-1),(x+.04,y,-1),(x+dx,y+Z.uniform(-.2,.2),-1+l)]","vs+=[(x-.04,y,z_),(x+.04,y,z_),(x+dx,y+Z.uniform(-.2,.2),z_+l)]")
def wedge(x,y,u,v):      # 麦畑のふちと角を、まっすぐにしない
    A=set(map(tuple,WC+WO)); px,py=x+u,y-v; e=.10+.09*noise.noise((px*2.1,py*2.1,8)); m=9
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            if (dx or dy) and (x+dx,y+dy) not in A: m=min(m,math.hypot(max(0,abs(px-x-dx)-.5),max(0,abs(py-y-dy)-.5)))
    return m<e
exec(v3)''')
r("'e3_ids.npy'","'m9_ids.npy'"); r("cells=[[i,j,hs[i,j],ty[i,j]]","hm=dict(n=4,w=NX*4+1,h=NY*4+1,v=[round(max(-.95,Hf(*wpos(a/4-.5,b/4-.5))),2) for b in range(NY*4+1) for a in range(NX*4+1)]),cells=[[i,j,round(max(-.95,hs[i,j]),2),ty[i,j]]"); r("open('e3_ids.json','w')","open('m9_ids.json','w')")
open('/home/claude/proto/e4.py','w').write(s)
