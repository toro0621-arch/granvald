"""まとめる→UV→焼き込み→GLB。 python export.py 出力フォルダ 色の大きさ 影の大きさ サンプル"""
import sys,time,random,os
from model import *
out,SZ,SO,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);T=time.time()
build(True);from rig import PIV as _P;PIV={k:(tuple(v[0]),v[1]) for k,v in _P().items()}
import json
names=list(PIV)
# 外せる武器は、離れた所で焼く（手や腕の影が焼き付かないように）
AWAY={'gun':V((0,12,0)),'scarf':V((10,0,0)),'flap':V((16,0,0)),'cape':V((22,0,0)),'ban_F':V((-10,0,0)),'ban_B':V((-14,0,0))}
for o in PARTS:
    if o['bone'] in AWAY:o.data.transform(M.Translation(AWAY[o['bone']]))
dg=C.evaluated_depsgraph_get()
def app(o):
    n=D.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=n
    if 'tone' not in o.data.attributes:
        t=o.data.attributes.new('tone','FLOAT_COLOR','CORNER');t.data.foreach_set('color',[1.0]*(4*len(o.data.loops)))
    a=n.attributes.new('bid','INT','FACE');a.data.foreach_set('value',[names.index(o['bone'])]*len(n.polygons))
rn=random.Random(3);hair=[];glow=[];arm_=[]
for o in PARTS:
    app(o);m=o.data.materials[0].name
    (hair if m=='glass' else glow if m=='glow' else arm_).append(o)
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in L];C.view_layer.objects.active=L[0];bpy.ops.object.join();L[0].name=n;return L[0]
A=join(arm_,'armor');H=join(hair,'glass');G=join(glow,'glow')
bpy.ops.object.select_all(action='DESELECT');A.select_set(True);C.view_layer.objects.active=A
if 'UVMap' not in A.data.uv_layers:A.data.uv_layers.new(name='UVMap')
A.data.uv_layers.active=A.data.uv_layers['UVMap'];A.data.uv_layers['UVMap'].active_render=True
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
import numpy as np
# 顔・胸・盾は、絵を細かくする
F_=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',F_);LT=np.zeros(len(A.data.polygons),int);A.data.polygons.foreach_get('loop_total',LT)
SC=np.ones(len(names));SC[names.index('head')]=1.7;SC[names.index('body')]=1.2;SC[names.index('gun')]=1.15
uv=np.zeros(len(A.data.loops)*2,np.float32);UL=A.data.uv_layers.active.data;UL.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(SC[F_],LT)[:,None];UL.foreach_set('uv',uv.astype(np.float32).ravel())
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=.0014,rotate=True,scale=True);bpy.ops.object.mode_set(mode='OBJECT')
UL=A.data.uv_layers.active.data;UL.foreach_get('uv',(q:=np.zeros(len(A.data.loops)*2,np.float32)));print('uvrange',q.min(),q.max())
print('uv',time.time()-T,len(A.data.polygons),flush=True)
PR={'camo':(.92,0),'clothF':(.90,0),'hm':(.38,.66),'hr':(.33,.74),'wood':(.60,.03),'emb':(.86,.05),'grip':(.60,.40),'belt':(.80,.02),'mount':(.46,.50),'rivet':(.44,.62),'pouch':(.78,.04),'glass':(.1,.1),'navy':(.45,.34),'navy2':(.50,.34),'gray':(.45,.46),'gray2':(.50,.45),'gold':(.42,.70),'white':(.6,.05),'gun':(.42,.68),'rifle':(.46,.55),'rifle2':(.52,.45),'steel':(.42,.72),'axe':(.44,.72),'dark':(.8,0),'inner':(.52,.45),'yel':(.41,.62),'yel2':(.46,.55),'met':(.50,.55),'met2':(.58,.35),'pipe':(.47,.62),'red':(.72,.05),'redp':(.55,.20),'lampo':(.22,0),'lampw':(.25,0),'lensb':(.10,.1),'rub':(.62,.10),'cloth':(.95,0),'horn':(.62,0),'chain':(.42,.72),'wrap':(.72,.08),'glow':(.5,0)}
ic=D.images.new('col',SZ,SZ);io=D.images.new('orm',SO,SO);io.colorspace_settings.name='Non-Color'
s=C.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=SPP;s.render.bake.margin=6;s.render.bake.use_clear=True
def nodes(m,mode):
    m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes;L=nt.links;n=m.name;c=COL[n];ro,me=PR[n]
    def new(t,**k):
        q=N.new(t);[setattr(q,a,b) for a,b in k.items()];return q
    def mth(op,a,b,cl=False):
        q=new('ShaderNodeMath',operation=op,use_clamp=cl)
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L.new(v,q.inputs[i])
        return q.outputs[0]
    tc=new('ShaderNodeTexCoord').outputs['Object'];tc0=tc;HD_=n in('hm','hr')
    if HD_:_m=new('ShaderNodeVectorMath',operation='SCALE');_m.inputs['Scale'].default_value=2.6;L.new(tc,_m.inputs[0]);tc=_m.outputs[0]   # 兜は小さいので、もようも細かく
    def nz(sc,det=4,str_=None):
        q=new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=det;L.new(tc,q.inputs['Vector'])
        if str_:mp=new('ShaderNodeMapping');mp.inputs['Scale'].default_value=str_;L.new(tc,mp.inputs[0]);L.new(mp.outputs[0],q.inputs['Vector'])
        return q.outputs[0]
    def ao(d,ins=False,k=6):q=new('ShaderNodeAmbientOcclusion',samples=k,inside=ins);q.inputs['Distance'].default_value=d;return q.outputs['AO']
    big=nz(1.7);mid=nz(5.5,6);fine=nz(30,7);strk=nz(11,6,(1,1,.10));scr=nz(26,4,(1,1,.22))
    sep=new('ShaderNodeSeparateXYZ');L.new(tc0,sep.inputs[0]);z=sep.outputs[2]
    S=lambda x,a,b:mth('DIVIDE',mth('SUBTRACT',x,a),b-a,True)   # a→b を 0→1 に
    flat=n in('dark','white','lampo','lampw','lensb')
    # とがった角：角を丸めたときの面の向きと、もとの向きの差で見つける（薄い板でも全体が白くならない）
    ge=new('ShaderNodeNewGeometry').outputs['Normal']
    def bv(r,k):
        q=new('ShaderNodeBevel',samples=k);q.inputs['Radius'].default_value=r;d=new('ShaderNodeVectorMath',operation='DOT_PRODUCT');L.new(q.outputs[0],d.inputs[0]);L.new(ge,d.inputs[1]);return d.outputs['Value']
    out_=S(ao(.05,k=8),.62,.90)                                     # へこんだ角はのぞく
    eg=mth('MULTIPLY',S(bv(.012 if HD_ else .026,8),.975,.86),out_)
    zone=mth('MULTIPLY',S(bv(.026 if HD_ else .055,8),.995,.93),out_)
    edge=mth('MULTIPLY',eg,mth('ADD',.30,S(fine,.40,.58)),True)
    at=new('ShaderNodeAttribute');at.attribute_name='edge'
    line_=mth('MULTIPLY',mth('MULTIPLY',at.outputs['Fac'],out_),mth('ADD',.16,mth('MULTIPLY',S(fine,.36,.62),mth('ADD',.35,S(mid,.35,.60)))),True)
    edge=mth('MAXIMUM',edge,mth('MULTIPLY',line_,.58))
    wide=mth('MULTIPLY',zone,S(mid,.40,.66))
    chip=mth('MULTIPLY',mth('MULTIPLY',S(fine,.56,.60),zone),S(mid,.50,.60))   # ハゲは角の近くだけ
    scratch=mth('MULTIPLY',0,0)
    dust=mth('MULTIPLY',S(z,1.0,0),mth('ADD',.70,mth('MULTIPLY',S(big,.3,.7),.30)),True)
    if flat or n in('camo','clothF','cloth','wrap','pouch','redp','emb','belt','wood'):edge=mth('MULTIPLY',edge,.25 if n=='pouch' else 0);wide=mth('MULTIPLY',wide,0);chip=mth('MULTIPLY',chip,0);scratch=mth('MULTIPLY',scratch,0)
    if n=='dark':dust=mth('MULTIPLY',dust,0)
    if n in('navy2','gray2','met2','rub'):edge=mth('MULTIPLY',edge,.5)
    worn=mth('ADD',mth('MULTIPLY',edge,.95),mth('MULTIPLY',mth('ADD',chip,scratch,True),.65),True)
    em=new('ShaderNodeEmission');o=new('ShaderNodeOutputMaterial');L.new(em.outputs[0],o.inputs[0])
    def mix(f,A,Bc):
        q=new('ShaderNodeMix',data_type='RGBA');L.new(f,q.inputs['Factor'])
        for i,v in((6,A),(7,Bc)):
            if isinstance(v,tuple):q.inputs[i].default_value=(*v,1)
            else:L.new(v,q.inputs[i])
        return q.outputs[2]
    def camo():
        """迷彩：砂色の地に、緑・こい緑・さび茶のまだら。すそは泥で茶色く"""
        def nw(sc,seed,d):
            q=new('ShaderNodeTexNoise');mp=new('ShaderNodeMapping');mp.inputs['Location'].default_value=(seed*7.3,seed*3.1,seed*5.7);L.new(tc,mp.inputs[0]);w=new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=sc*2.2;L.new(mp.outputs[0],w.inputs['Vector']);ad=new('ShaderNodeVectorMath',operation='MULTIPLY_ADD');L.new(w.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=(d,d,d);L.new(mp.outputs[0],ad.inputs[2]);q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=1.2;L.new(ad.outputs[0],q.inputs['Vector']);return q.outputs[0]
        c0=mix(S(nw(3.9,1,.10),.495,.515),(.140,.120,.072),(.060,.066,.038));c0=mix(S(nw(4.3,2,.10),.562,.582),c0,(.080,.045,.031));c0=mix(S(nw(4.2,3,.10),.562,.582),c0,(.029,.033,.022))
        wv=nz(120,2);c0=mix(mth('MULTIPLY',S(wv,.35,.70),.22),c0,(.012,.012,.008));c0=mix(mth('MULTIPLY',mth('ADD',S(z,3.3,2.0),mth('MULTIPLY',S(mid,.45,.65),.25),True),.55),c0,(.050,.034,.020));cv=mth('ADD',.42,mth('MULTIPLY',ao(.22,k=10),.62));q=new('ShaderNodeVectorMath',operation='SCALE');L.new(c0,q.inputs[0]);L.new(cv,q.inputs['Scale']);return q.outputs[0]
    def lion(base):
        """前垂れの金の獅子（設定画から抜いた形）"""
        o=AWAY['ban_F'];sx=new('ShaderNodeSeparateXYZ');L.new(tc0,sx.inputs[0]);u=mth('DIVIDE',mth('ADD',sx.outputs[0],-o.x+(207-174)*FS),68*FS);v=mth('DIVIDE',mth('ADD',sx.outputs[2],-(702-480)*FS),112*FS);cb=new('ShaderNodeCombineXYZ');L.new(u,cb.inputs[0]);L.new(v,cb.inputs[1]);im_=new('ShaderNodeTexImage');im_.image=D.images.load(os.path.abspath('ref/lion.png'),check_existing=True);im_.image.colorspace_settings.name='Non-Color';im_.extension='CLIP';L.new(cb.outputs[0],im_.inputs[0]);return mix(mth('MULTIPLY',im_.outputs[0],mth('ADD',.62,mth('MULTIPLY',S(fine,.62,.42),.33))),base,(.250,.172,.050))
    if mode=='c':
        var=mth('ADD',.76,mth('ADD',mth('MULTIPLY',S(big,.3,.7),.20),mth('ADD',mth('MULTIPLY',S(mid,.3,.7),.11),mth('MULTIPLY',S(strk,.3,.7),.12))))
        cav=mth('ADD',.26,mth('MULTIPLY',ao(.15,k=10),.74));v=mth('MULTIPLY',var,cav) if not flat else mth('ADD',1,0)
        a=new('ShaderNodeVectorMath',operation='SCALE');a.inputs[0].default_value=c;L.new(v,a.inputs['Scale'])
        tn=new('ShaderNodeAttribute');tn.attribute_name='tone';ml=new('ShaderNodeVectorMath',operation='MULTIPLY');L.new(a.outputs[0],ml.inputs[0]);L.new(tn.outputs['Color'],ml.inputs[1]);a=ml
        if n=='camo':a=type('q',(),{'outputs':[camo()]})
        if n=='clothF':a=type('q',(),{'outputs':[lion(a.outputs[0])]})   # 資料から取った面ごとの濃淡
        lum=sum(c)/3;pale=tuple(q*.55+lum*.45+.050 for q in c);bare=(.46,.33,.16) if n in('gold','rivet') else (.27,.245,.215) if n not in('hm','hr','gun','rifle','rifle2','axe','inner','met','met2','pipe','rub','chain','yel','yel2','steel') else (.30,.31,.315) if not HD_ else (.40,.405,.40)
        col=mix(mth('MULTIPLY',wide,.44 if n in('yel','yel2') else .26),a.outputs[0],pale)
        col=mix(mth('MULTIPLY',dust,.11),col,(.125,.130,.132))
        # すき間にたまった黒い汚れ
        grime=mth('MULTIPLY',S(ao(.07,k=10),.72,.30),.62) if not flat else mth('ADD',0,0)
        col=mix(grime,col,(.010,.010,.011));col=mix(worn,col,bare)
        if n=='wood':
            gr=nz(26,7,(1,.030,1));g2=nz(9,5,(1,.06,1));col=mix(mth('MULTIPLY',S(gr,.42,.58),.80),col,(.017,.0075,.0045));col=mix(mth('MULTIPLY',S(g2,.42,.66),.45),col,(.175,.080,.038));col=mix(mth('MULTIPLY',S(nz(3.1,5),.52,.70),.45),col,(.028,.014,.009))
        if not flat:   # さび・こげ・雨だれ
            rn_=nz(17,8);rz_=nz(4.2,5);st_=nz(9,5,(1,1,.07));k={'wood':.45,'emb':.6,'belt':.4,'redp':.45,'cloth':.60,'clothF':.60,'camo':.18,'rivet':.35,'wrap':.4,'pouch':.4,'met':.16,'met2':.14,'pipe':.16,'hm':.34,'hr':.25,'yel':.72,'yel2':.76,'gold':.60,'steel':.45}.get(n,.22)
            ru=mth('MULTIPLY',mth('MULTIPLY',S(rn_,.45,.57),S(rz_,.36,.56)),mth('ADD',.34,mth('MULTIPLY',mth('MAXIMUM',zone,S(ao(.10,k=8),.86,.45)),1.0)),True)
            col=mix(mth('MULTIPLY',mth('MULTIPLY',S(st_,.42,.66),S(big,.30,.60)),.55*k),col,(.060,.040,.028))
            col=mix(mth('MULTIPLY',S(nz(2.6,6),.48,.68),.07),col,(.070,.062,.056))
            col=mix(mth('MULTIPLY',ru,.62 if k>.7 else .30),col,(.105,.050,.026))
            er=mth('MULTIPLY',mth('MULTIPLY',zone,S(fine,.40,.60)),mth('ADD',.45,S(mid,.40,.62)),True);col=mix(mth('MULTIPLY',er,.62 if k>.7 else .35),col,(.070,.036,.020))
            if n in('hm','hr','yel','yel2','met','pipe','gold','steel'):   # はがれて、さびの出たあと・ひっかきキズ
                pq=mth('MULTIPLY',S(nz(6.2,9),.590,.602),S(nz(1.9,3),.44,.54));col=mix(mth('MULTIPLY',pq,.26),col,(.092,.047,.029));pr=mth('MULTIPLY',mth('SUBTRACT',S(nz(6.2,9),.578,.590),S(nz(6.2,9),.590,.602),True),S(nz(1.9,3),.44,.54));col=mix(mth('MULTIPLY',pr,.22),col,(.20,.21,.22))
                sk=mth('MULTIPLY',S(nz(7,3,(3.4,3.4,.42)),.690,.700),S(nz(3.1,3),.52,.60));col=mix(mth('MULTIPLY',sk,.6),col,(.035,.032,.030))
            if n in('hm','hr','yel','yel2','met','gold','steel','pipe'):   # 細いひっかき傷（明るい線と、その横の黒い線）
                for sc_,st in((6.5,(5,5,.30)),(6.0,(.34,4.2,5))):
                    q_=nz(sc_,3,st);a_=S(nz(2.7,3),.50,.58);col=mix(mth('MULTIPLY',mth('MULTIPLY',S(q_,.655,.662),mth('SUBTRACT',1,S(q_,.676,.682))),mth('MULTIPLY',a_,.75)),col,(.235,.235,.235) if n!='gold' else (.42,.30,.16));col=mix(mth('MULTIPLY',mth('MULTIPLY',S(q_,.640,.646),mth('SUBTRACT',1,S(q_,.654,.658))),mth('MULTIPLY',a_,.7)),col,(.022,.020,.019))
            if n in('cloth','clothF','emb'):
                wv=nz(3.4,7);col=mix(mth('MULTIPLY',S(wv,.46,.70),.62),col,(.030,.008,.007));col=mix(mth('MULTIPLY',S(nz(48,4),.52,.64),.30),col,(.028,.010,.008));col=mix(mth('MULTIPLY',S(z,2.0,1.35),.55),col,(.030,.012,.009))
            sp=mth('MULTIPLY',S(nz(62,3),.66,.70),S(mid,.40,.55));col=mix(mth('MULTIPLY',sp,.75*k),col,(.045,.024,.014))
        if n=='white':col=mix(mth('MULTIPLY',mth('MAXIMUM',S(nz(13,7),.545,.575),mth('MULTIPLY',S(nz(4,6),.50,.62),.55)),.88),col,(.085,.092,.105));col=mix(mth('MULTIPLY',S(nz(5,5),.40,.70),.35),col,(.20,.18,.15))
        if n in('yel','yel2','met','met2'):   # 足もとほど、こびりついた泥
            col=mix(mth('MULTIPLY',mth('MULTIPLY',S(z,1.45,.10),mth('ADD',.30,mth('MULTIPLY',mth('MAXIMUM',S(nz(5,7),.44,.60),S(ao(.09,k=8),.90,.50)),.70)),True),.62),col,(.098,.078,.053))
        L.new(col,em.inputs[0])
    else:
        ro_=mth('ADD',ro-.17,mth('ADD',mth('MULTIPLY',S(big,.3,.7),.12),mth('ADD',mth('MULTIPLY',S(mid,.3,.7),.16),mth('MULTIPLY',S(strk,.3,.7),.10))))
        ro_=mth('ADD',ro_,mth('SUBTRACT',mth('MULTIPLY',dust,.10),mth('MULTIPLY',worn,.12)),True)
        me_=mth('ADD',me,mth('SUBTRACT',mth('MULTIPLY',worn,.45 if not flat else 0),mth('MULTIPLY',dust,min(me,.30))),True)
        cb=new('ShaderNodeCombineColor');L.new(ao(1.1,k=10),cb.inputs[0]);L.new(ro_,cb.inputs[1]);L.new(me_,cb.inputs[2]);L.new(cb.outputs[0],em.inputs[0])
    im=new('ShaderNodeTexImage');im.image=ic if mode=='c' else io;nt.nodes.active=im;im.select=True
for mode,im,f in(('c',ic,'color'),('o',io,'orm')):
    for m in {m for m in A.data.materials}:nodes(m,mode)
    bpy.ops.object.bake(type='EMIT');im.filepath_raw=f'{out}/{f}.png';im.file_format='PNG';im.save();print(f,time.time()-T,flush=True)
# 部位ごとに分けて、関節つきの入れ子にする
A.data.attributes.remove(A.data.attributes['tone'])
def single(o,n):
    m=D.materials.new(n);m.use_nodes=True;o.data.materials.clear();o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));return m
for o,n in((A,'armor_mat'),(H,'glass_mat'),(G,'glow_mat')):single(o,n)
E={}
for n in names:e=D.objects.new(n,None);C.scene.collection.objects.link(e);E[n]=e
gl=lambda m:(lambda l,q:[round(x,5) for x in(l.x,l.z,-l.y,q.x,q.z,-q.y,q.w)])(m.to_translation(),m.to_3x3().to_quaternion())
for n,(p,par) in PIV.items():
    if par:E[n].parent=E[par]
    E[n].location=V(p)-(V(PIV[par][0]) if par else V())
json.dump({'head':[PIV['head'][0][0],PIV['head'][0][2],-PIV['head'][0][1]]},open(out+'/hp.json','w'))
def give(o,b):o.data.transform(M.Translation(-V(PIV[b][0])-AWAY.get(b,V())));o.parent=E[b];o.location=(0,0,0)
ids=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',ids)
for i,n in enumerate(names):
    if not (ids==i).any():continue
    q=A.copy();q.data=A.data.copy();q.name='m_'+n;C.scene.collection.objects.link(q);bm=bmesh.new();cn=None
    # 面を消しても角の向きを残すため、編集操作で消す
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);C.view_layer.objects.active=q
    q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.object.mode_set(mode='OBJECT');q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.delete(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
    q.data.attributes.remove(q.data.attributes['bid']);give(q,n)
D.objects.remove(A)
for o,b_ in((H,'head'),(G,'head')):o.data.attributes.remove(o.data.attributes['bid']);give(o,b_)
bpy.ops.export_scene.gltf(filepath=f'{out}/raw.glb',export_format='GLB',export_apply=False,export_yup=True,export_cameras=False,export_lights=False,export_animations=False)
print('ALL',time.time()-T,os.path.getsize(f'{out}/raw.glb')/1e6)
