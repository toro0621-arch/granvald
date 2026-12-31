"""戦闘の背景・近い景色（磨き直し）。python mzlay3.py サンプル 倍率 層,... [左 右（0〜1）] → mz/N3_<層>.png
層ごとに真横から平行に写す（左右がつながる。1枚＝画面4000ドット分）。層には同じくらいの距離の物だけを置く。g＝地面だけは遠近のあるカメラ。"""
import sys; sm=sys.argv[1]; RS=float(sys.argv[2]); only=sys.argv[3].split(','); BX=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (0,1)
src=open('/home/claude/proto/mzlay.py').read(); sys.argv=['x',sm]
exec(src[:src.index("MAP=['MMMMM")])
S=6.2; R2=math.sqrt(.5); K=S*R2; Z=random.Random(2024); ty={}; ch={}; NX,NY=24,28; LAMPS=[]; hs={}
i=src.index("# 草地の材質に、道と石畳を足す"); exec(src[i:src.index("IDS=[]      #")])
def rec(*a): pass
i=src.index("def rock(x,y,z,s):"); exec(src[i:src.index("def track(f,*a)")])
wpos=lambda i,j:(i,j)
BS=open('/home/claude/proto/builds.py').read().split("def at(x,y)")[0]; assert '/2-.03),(w+2*ov-.1' in BS; exec(BS.replace('/2-.03),(w+2*ov-.1','/2-.12),(w+2*ov-.1'))      # 屋根の下地が瓦から突き出ないように
import numpy as np
def weather(m,dirt,amt,z1,bump,sc=9,moss=None):      # 使い込まれた感じ：地面ぎわの泥、雨だれ、こけ、表面のざらつき
    nt=m.node_tree;N=nt.nodes;L=nt.links;b=N['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=N.new('ShaderNodeNewGeometry');sx=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],sx.inputs[0])
    mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.6,2.6,.45);L.new(g.outputs['Position'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.4;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.7;L.new(mp.outputs[0],n.inputs['Vector'])
    r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.2;r.inputs[2].default_value=z1;r.inputs[3].default_value=.42;r.inputs[4].default_value=0;L.new(sx.outputs[2],r.inputs[0]);a=N.new('ShaderNodeMath');L.new(n.outputs[0],a.inputs[0]);L.new(r.outputs[0],a.inputs[1])
    q=N.new('ShaderNodeMapRange');q.inputs[1].default_value=.52;q.inputs[2].default_value=.86;q.inputs[4].default_value=amt;L.new(a.outputs[0],q.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(q.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);x.inputs[7].default_value=(*dirt,1);o=x.outputs[2]
    if moss:
        k=N.new('ShaderNodeTexNoise');k.inputs['Scale'].default_value=.75;k.inputs['Detail'].default_value=8;k.inputs['Roughness'].default_value=.75;L.new(g.outputs['Position'],k.inputs['Vector']);w=N.new('ShaderNodeMapRange');w.inputs[1].default_value=.53;w.inputs[2].default_value=.70;w.inputs[4].default_value=.75;L.new(k.outputs[0],w.inputs[0]);y=N.new('ShaderNodeMix');y.data_type='RGBA';L.new(w.outputs[0],y.inputs[0]);L.new(o,y.inputs[6]);y.inputs[7].default_value=(*moss,1);o=y.outputs[2]
    L.new(o,b.inputs['Base Color']);f=N.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=sc;f.inputs['Detail'].default_value=6;L.new(mp.outputs[0] if bump>.05 else g.outputs['Position'],f.inputs['Vector']);u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=.8;u.inputs['Distance'].default_value=bump;L.new(f.outputs[0],u.inputs['Height']);L.new(u.outputs[0],b.inputs['Normal'])
weather(VM['pl'],(.17,.125,.075),.85,1.9,.035,7); weather(VM['wd'],(.035,.024,.016),.6,1.4,.06,6); weather(VM['st'],(.055,.055,.035),.85,.9,.05,5); weather(VM['dr'],(.04,.025,.015),.7,1.3,.06,7)
for q in('red','gray'): weather(RF[q],(.035,.026,.020),.55,.3,.02,8,moss=(.060,.075,.024))
# 樹冠の形を足す：枝下が低く、丸くこんもりした木（傘の形だけだと同じに見える）
KIND['elm']=dict(cz=3.7,rx=2.15,rz=2.35,clear=.75,n=40,pad=.78,flat=.66,tr=.30,pal=0,low=-.55)
KIND['lime']=dict(cz=3.9,rx=1.75,rz=2.75,clear=.6,n=40,pad=.70,flat=.70,tr=.25,pal=1,low=-.60)
for sd,kd in((41,'elm'),(44,'elm'),(52,'lime'),(57,'elm')): lib('b',broad3,sd,kd)
lib('b',broad3,61,'lime'); LIB['b']=LIB['b'][5:]+LIB['b'][:1]+LIB['b'][3:4]
for sd,ta,pa in((23,1.28,1),(27,.80,0),(31,1.05,1)): lib('c',conifer2,sd,ta,pa)
for L0 in LIB.values():      # 根もとを地面の高さで切りそろえる（下にはみ出した幹が透けて見えないように）
    for L_ in L0:
        for me in L_:
            q=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',q); q[2::3]=np.maximum(q[2::3],0); lf=max(max(v.co.z for v in m2.vertices) for m2 in L_ if 'bark' not in m2.materials[0].name); q[2::3]=np.minimum(q[2::3],lf*.985) if 'bark' in me.materials[0].name else q[2::3]; me.vertices.foreach_set('co',q); me.update()
DZ=dict(a=36,b=48,c=68,d=100,e=155); W_=lambda k:62*DZ[k]/26; LY={k:[] for k in 'abcdeg'}
def on(k,f): b=set(D.objects.keys()); f(); LY[k]+=[n for n in D.objects.keys() if n not in b]
def P(p,k,x,ang=0,sc=1.2,dz=0): on(k,lambda:p.put(x,DZ[k]-26+dz,0,ang,sc))
def tr(f,k,x,s,dz=0): on(k,lambda:f(x,DZ[k]-26+dz,0,s))
def wood(k,x0,x1,sp,s0,s1,con=.45,rows=2,dy=3.,und=1.):
    """林：奥の列から手前へ。下草のやぶで足もとをうめる"""
    for r in range(rows,-1,-1):
        x=x0+Z.uniform(0,sp)
        while x<x1:
            f=conifer if noise.noise((x*.045+7*ord(k),r*1.3,2))+Z.uniform(-.22,.22)>.30-con*.65 else broad
            tr(f,k,x,Z.uniform(s0,s1)*(1+.10*r),r*dy+Z.uniform(-.8,.8)); x+=sp*Z.uniform(.65,1.45)
    n=int((x1-x0)/sp*2.4*und)
    for q in range(n): tr(shrub,k,Z.uniform(x0,x1),Z.uniform(.8,1.5)*s1/1.1,Z.uniform(-1.4,rows*dy))
if any(k in only for k in 'abcg'): H1=[house(3.5,2.4,1.6,1.6,seed=61),house(3.3,2.4,1.8,1.7,'gray',seed=62),house(3.6,2.5,1.9,1.7,front='gable',seed=63),house(3.4,2.3,1.6,1.5,seed=64),house(4.2,2.5,1.7,1.7,'gray',seed=65)]
if 'a' in only:
    for x,l,a in((-33,5,0),(-28,5,0),(9,5,0),(14,5,0),(31,5,0)): P(fence(l),'a',x,a,1.0)
    P(barrels(),'a',-17,0,1.1); P(cart(),'a',20.5,10,1.2); P(H1[1],'a',-9,17,1.35); tr(broad,'a',36.5,.66); tr(conifer,'a',2.5,.60); tr(conifer,'a',4.4,.42,1.2)
    for x in(-39.5,-36,-22,-20.8,-13.2,-3,5.6,17.3,25.6,27,34,38.6): tr(shrub,'a',x,Z.uniform(.65,1.15),Z.uniform(-.3,1.2))
if 'b' in only:
    for x,h,a in((-46,0,17),(-37,2,-14),(-15,3,-20),(16,0,15),(24.5,1,-13),(47,4,-18)): P(H1[h],'b',x,a,1.35)
    P(well(),'b',-29,0,1.3); wood('b',-27,-19,3.0,.55,.80,.45,1,2.2); wood('b',-7,9,3.2,.55,.85,.4,1,2.2); wood('b',31,42,3.0,.6,.88,.45,1,2.2); wood('b',-55.5,-50.5,3,.6,.8,.5,1,2.2)
    for x in(-42,-10.5,20.3): P(fence(5),'b',x,0,1.1)
    for x in(-49.5,-41,-33.4,-31.5,-18.6,-11.3,12.4,19.6,21,28.3,43.5,50.8): tr(shrub,'b',x,Z.uniform(.6,1.0),-1.5+Z.uniform(-.4,.6))
    P(barrels(),'b',-33.2,0,1.1,-1.5); P(cart(),'b',12.2,-14,1.1,-1.6)
if 'c' in only:
    wood('c',-80,-53,3.6,.75,1.08,.4,2,3); wood('c',-35,-11,3.6,.75,1.08,.45,2,3); wood('c',12,35,3.6,.75,1.08,.4,2,3); wood('c',55,80,3.6,.75,1.08,.45,2,3)
    for x,h,a in((-47,1,14),(-40,3,-16),(-4,2,-15),(6,0,18),(42,4,14),(50,2,-14)): P(H1[h],'c',x,a,1.35)
    for q in range(16): tr(shrub,'c',Z.choice((-51,-43,-37,-8,1,10.5,38,46,54))+Z.uniform(-1.5,1.5),Z.uniform(.7,1.2),Z.uniform(-1,2))
if 'd' in only: wood('d',-117,-60,4.6,.95,1.4,.45,3,4); wood('d',-50,24,4.6,.95,1.4,.5,3,4); wood('d',36,117,4.6,.95,1.4,.45,3,4)
if 'e' in only: wood('e',-183,183,5.2,1.15,1.8,.6,3,6,.7)
# 端の物は反対側にも置いて、左右をつなぐ
for k in 'abcde':
    w=W_(k)
    for n in list(LY[k]):
        o=D.objects[n]; X=(o.matrix_basis@V(o.bound_box[0])).x; x=o.location.x if abs(o.location.x)>.01 else X
        if abs(x)>w/2-14: q=o.copy(); C.scene.collection.objects.link(q); q.location.x-=math.copysign(w,x); LY[k].append(q.name)
for k in 'abcd':
    y=DZ[k]-26; w=W_(k)/2+20; o=mesh('catch',[(-w,y-3.0,.0),(w,y-3.0,.0),(w,y+14,.0),(-w,y+14,.0)],[(0,1,2,3)],GRASS); o.is_shadow_catcher=True; LY[k].append(o.name)
if 'g' in only:
    exec(open('/home/claude/proto/ground3.py').read())
MS={o.name for o in D.objects if o.type=='MESH'}
for o in D.objects:       # 日ざしを強めに、影をくっきり（遠い山と同じ向き）
    if o.type=='LIGHT' and o.data.use_shadow: o.rotation_euler=[math.radians(a) for a in(50,0,-46)]; o.data.energy=4.9; o.data.angle=math.radians(1.2)
C.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.62; C.scene.cycles.max_bounces=5; C.scene.cycles.sample_clamp_indirect=4
RR=C.scene.render; RR.resolution_x=int(4000*RS); RR.resolution_y=int(1000*RS); RR.use_border=RR.use_crop_to_border=True
for k in only:
    keep=set(LY[k])
    for n in MS: D.objects[n].hide_render=n not in keep
    if k=='g': cam.data.type='PERSP'; cam.location=(0,-26,2.6); cam.data.lens=36*26/62; cam.rotation_euler=(math.pi/2,0,0); cam.data.shift_y=(6.6-2.6)/62; cam.data.clip_start=.5; cam.data.clip_end=6000; b=(0,.262)
    else:      # 足もとが、もとの遠近と同じ高さ（758＋2.6/幅×4000）に来るように
        w=W_(k); e=math.atan(2.6/DZ[k]); cam.data.type='ORTHO'; cam.data.ortho_scale=w; cam.data.shift_y=0; row=758+2.6/w*4000; up=(row-500)/4000*w; d=V((0,math.cos(e),-math.sin(e))); cam.rotation_euler=(math.pi/2-e,0,0); cam.location=V((0,DZ[k]-26,up/math.cos(e)))-d*120; cam.data.clip_end=900; b=dict(a=(.08,.46),b=(.10,.48),c=(.13,.50),d=(.14,.50),e=(.17,.48))[k]
    RR.border_min_x,RR.border_max_x=BX; RR.border_min_y,RR.border_max_y=b; RR.filepath=f'/home/claude/proto/mz/N3_{k}.png'; bpy.ops.render.render(write_still=True); print('層',k,len(keep),b,flush=True)
