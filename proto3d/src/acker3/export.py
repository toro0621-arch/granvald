"""まとめる→UV→焼き込み→GLB。 python export.py 出力フォルダ 色の大きさ 影の大きさ サンプル"""
import sys,time,random,os
from model import *
out,SZ,SO,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);T=time.time()
build()
t=lambda v:tuple(v)
AP=AR.PV;PIV={'body':((0,0,BD.Q(0,0,960).z),'hip'),'hip':((0,.06,LG.HP.z),None),'cano':(t(BD.Q(0,350,180)),'body'),'crate':(t(BD.Q(0,690,870)),'body'),'pilot':(t(BD.Q(0,320,520)),'body'),'cl_F':(t(BD.W_(0,150,1022)),'hip')}
for q in 'RL':
    PIV['arm_'+q]=(t(AP['arm_'+q]),'body');PIV['fore_'+q]=(t(AP['fore_'+q]),'arm_'+q);PIV['hand_'+q]=(t(AP['hand_'+q]),'fore_'+q)
    m_=lambda v:(v.x*(1 if q=='R' else -1),v.y,v.z)
    for b,p,a in(('thigh',LG.HP,'hip'),('shin',LG.KN,'thigh_'),('foot',LG.AN,'shin_')):PIV[f'{b}_{q}']=(m_(p),a+(q if a.endswith('_') else ''))
PIV['gun']=(t(AP['gun']),'hand_R')
for k in('cw_A_L','cw_B_L','cw_T_L'):PIV[k]=(t(AP[k]),'hand_L')
for k in('shirt','denim','hat','hat2','hair','skin'):PIV['p_'+k]=(PIV['pilot'][0],'pilot')      # 操縦士は、色を変えられるように布ごとに分ける
for o in PARTS:
    k='p_'+o.data.materials[0].name
    if o['bone']=='pilot' and k in PIV:o['bone']=k
import json;json.dump({k:[list(v[0]),v[1]] for k,v in PIV.items()},open(out+'/piv.json','w'))
names=list(PIV)
# 外せる武器は、離れた所で焼く（手や腕の影が焼き付かないように）
AWAY={'gun':V((-10,0,0)),'crate':V((0,10,0)),'cano':V((0,0,8))}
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
A=join(arm_,'armor')
bpy.ops.object.select_all(action='DESELECT');A.select_set(True);C.view_layer.objects.active=A
if 'UVMap' not in A.data.uv_layers:A.data.uv_layers.new(name='UVMap')
A.data.uv_layers.active=A.data.uv_layers['UVMap'];A.data.uv_layers['UVMap'].active_render=True
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
import numpy as np
# 顔・胸・盾は、絵を細かくする
F_=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',F_);LT=np.zeros(len(A.data.polygons),int);A.data.polygons.foreach_get('loop_total',LT)
SC=np.ones(len(names));
for k in names:
    if k=='pilot' or k[:2]=='p_':SC[names.index(k)]=1.9
SC[names.index('body')]=1.1;SC[names.index('crate')]=.72;SC[names.index('cano')]=.85
uv=np.zeros(len(A.data.loops)*2,np.float32);UL=A.data.uv_layers.active.data;UL.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(SC[F_],LT)[:,None];UL.foreach_set('uv',uv.astype(np.float32).ravel())
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=.0014,rotate=True,scale=True);bpy.ops.object.mode_set(mode='OBJECT')
UL=A.data.uv_layers.active.data;UL.foreach_get('uv',(q:=np.zeros(len(A.data.loops)*2,np.float32)));print('uvrange',q.min(),q.max())
print('uv',time.time()-T,len(A.data.polygons),flush=True)
PR={'wood':(.82,0),'wood2':(.82,0),'canv':(.95,0),'rope':(.92,0),'tan':(.9,0),'skin':(.58,0),'hair':(.7,0),'hat':(.88,0),'hat2':(.8,0),'shirt':(.92,0),'denim':(.88,0),'copper':(.48,.45),'gunm':(.44,.62),'rivet':(.50,.55),'pouch':(.78,.04),'glass':(.1,.1),'navy':(.45,.34),'navy2':(.50,.34),'gray':(.45,.46),'gray2':(.50,.45),'gold':(.60,.30),'white':(.6,.05),'gun':(.42,.68),'rifle':(.46,.55),'rifle2':(.52,.45),'steel':(.42,.72),'axe':(.44,.72),'dark':(.8,0),'inner':(.52,.45),'yel':(.56,.18),'yel2':(.58,.15),'met':(.52,.50),'met2':(.58,.35),'pipe':(.47,.62),'red':(.72,.05),'redp':(.55,.20),'lampo':(.22,0),'lampw':(.25,0),'lensb':(.10,.1),'rub':(.62,.10),'cloth':(.95,0),'horn':(.62,0),'chain':(.42,.72),'wrap':(.72,.08),'glow':(.5,0)}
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
    tc=new('ShaderNodeTexCoord').outputs['Object']
    def nz(sc,det=4,str_=None):
        q=new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=sc;q.inputs['Detail'].default_value=det;L.new(tc,q.inputs['Vector'])
        if str_:mp=new('ShaderNodeMapping');mp.inputs['Scale'].default_value=str_;L.new(tc,mp.inputs[0]);L.new(mp.outputs[0],q.inputs['Vector'])
        return q.outputs[0]
    def ao(d,ins=False,k=6):q=new('ShaderNodeAmbientOcclusion',samples=k,inside=ins);q.inputs['Distance'].default_value=d;return q.outputs['AO']
    big=nz(1.7);mid=nz(5.5,6);fine=nz(30,7);strk=nz(11,6,(1,1,.10));scr=nz(26,4,(1,1,.22))
    sep=new('ShaderNodeSeparateXYZ');L.new(tc,sep.inputs[0]);z=sep.outputs[2]
    S=lambda x,a,b:mth('DIVIDE',mth('SUBTRACT',x,a),b-a,True)   # a→b を 0→1 に
    flat=n in('dark','white','lampo','lampw','lensb')
    # とがった角：角を丸めたときの面の向きと、もとの向きの差で見つける（薄い板でも全体が白くならない）
    ge=new('ShaderNodeNewGeometry').outputs['Normal']
    def bv(r,k):
        q=new('ShaderNodeBevel',samples=k);q.inputs['Radius'].default_value=r;d=new('ShaderNodeVectorMath',operation='DOT_PRODUCT');L.new(q.outputs[0],d.inputs[0]);L.new(ge,d.inputs[1]);return d.outputs['Value']
    out_=S(ao(.05,k=8),.62,.90)                                     # へこんだ角はのぞく
    eg=mth('MULTIPLY',S(bv(.026,8),.975,.86),out_)
    zone=mth('MULTIPLY',S(bv(.055,8),.995,.93),out_)
    edge=mth('MULTIPLY',eg,mth('ADD',.30,S(fine,.40,.58)),True)
    at=new('ShaderNodeAttribute');at.attribute_name='edge'
    line_=mth('MULTIPLY',mth('MULTIPLY',at.outputs['Fac'],out_),mth('ADD',.16,mth('MULTIPLY',S(fine,.36,.62),mth('ADD',.35,S(mid,.35,.60)))),True)
    edge=mth('MAXIMUM',edge,mth('MULTIPLY',line_,.58))
    wide=mth('MULTIPLY',zone,S(mid,.40,.66))
    chip=mth('MULTIPLY',mth('MULTIPLY',S(fine,.56,.60),zone),S(mid,.50,.60))   # ハゲは角の近くだけ
    scratch=mth('MULTIPLY',0,0)
    dust=mth('MULTIPLY',S(z,1.5,0),mth('ADD',.70,mth('MULTIPLY',S(big,.3,.7),.30)),True)
    if flat or n in('cloth','wrap','pouch','redp','wood','wood2','canv','rope','tan','skin','hair','hat','hat2','shirt','denim'):edge=mth('MULTIPLY',edge,.25 if n=='pouch' else 0);wide=mth('MULTIPLY',wide,0);chip=mth('MULTIPLY',chip,0);scratch=mth('MULTIPLY',scratch,0)
    if n=='dark':dust=mth('MULTIPLY',dust,0)
    if n in('navy2','gray2','met2','rub'):edge=mth('MULTIPLY',edge,.5)
    worn=mth('ADD',mth('MULTIPLY',edge,.80),mth('MULTIPLY',mth('ADD',chip,scratch,True),.65),True)
    em=new('ShaderNodeEmission');o=new('ShaderNodeOutputMaterial');L.new(em.outputs[0],o.inputs[0])
    def mix(f,A,Bc):
        q=new('ShaderNodeMix',data_type='RGBA');L.new(f,q.inputs['Factor'])
        for i,v in((6,A),(7,Bc)):
            if isinstance(v,tuple):q.inputs[i].default_value=(*v,1)
            else:L.new(v,q.inputs[i])
        return q.outputs[2]
    if mode=='c':
        var=mth('ADD',.76,mth('ADD',mth('MULTIPLY',S(big,.3,.7),.20),mth('ADD',mth('MULTIPLY',S(mid,.3,.7),.11),mth('MULTIPLY',S(strk,.3,.7),.12))))
        cav=mth('ADD',.26,mth('MULTIPLY',ao(.15,k=10),.74));v=mth('MULTIPLY',var,cav) if not flat else mth('ADD',1,0)
        a=new('ShaderNodeVectorMath',operation='SCALE');a.inputs[0].default_value=c;L.new(v,a.inputs['Scale'])
        tn=new('ShaderNodeAttribute');tn.attribute_name='tone';ml=new('ShaderNodeVectorMath',operation='MULTIPLY');L.new(a.outputs[0],ml.inputs[0]);L.new(tn.outputs['Color'],ml.inputs[1]);a=ml   # 資料から取った面ごとの濃淡
        lum=sum(c)/3;pale=tuple(q*.55+lum*.45+.050 for q in c);bare= (.27,.245,.215) if n not in('gun','rifle','rifle2','axe','inner','met','met2','gunm','pipe','rub','chain','yel','yel2','steel') else (.24,.25,.26)
        col=mix(mth('MULTIPLY',wide,.26),a.outputs[0],pale)
        col=mix(mth('MULTIPLY',dust,.46),col,(.115,.090,.068))
        # すき間にたまった黒い汚れ
        grime=mth('MULTIPLY',S(ao(.07,k=10),.72,.30),.62) if not flat else mth('ADD',0,0)
        col=mix(grime,col,(.010,.010,.011));col=mix(worn,col,bare)
        if not flat:   # さび・こげ・雨だれ
            rn_=nz(17,8);rz_=nz(4.2,5);st_=nz(9,5,(1,1,.07));k={'yel':.95,'yel2':.9,'redp':.8,'steel':.30,'cloth':.55,'gold':.85,'rivet':.8,'wrap':.35,'pouch':.4,'wood':.45,'wood2':.45,'canv':.40,'rope':.4,'tan':.45,'skin':.0,'hair':0,'hat':.18,'hat2':0,'shirt':.12,'denim':.12,'gunm':.35,'copper':.5,'met':.75,'pipe':.6}.get(n,.45)
            ru=mth('MULTIPLY',mth('MULTIPLY',S(rn_,.45,.57),S(rz_,.36,.56)),mth('ADD',.34,mth('MULTIPLY',mth('MAXIMUM',zone,S(ao(.10,k=8),.86,.45)),1.0)),True)
            col=mix(mth('MULTIPLY',mth('MULTIPLY',S(st_,.42,.66),S(big,.30,.60)),.55*k),col,(.060,.040,.028))
            col=mix(mth('MULTIPLY',S(nz(2.6,6),.48,.68),.14),col,(.080,.062,.050))
            col=mix(mth('MULTIPLY',ru,.62 if k>.7 else .42),col,(.118,.060,.036))
            er=mth('MULTIPLY',mth('MULTIPLY',zone,S(fine,.40,.60)),mth('ADD',.45,S(mid,.40,.62)),True);col=mix(mth('MULTIPLY',er,.62 if k>.7 else .35),col,(.070,.036,.020))
            if n in('yel','yel2','met','pipe','gold'):   # はがれて、さびの出たあと・ひっかきキズ
                pq=mth('MULTIPLY',S(nz(6.2,9),.590,.602),S(nz(1.9,3),.44,.54));col=mix(mth('MULTIPLY',pq,1.0 if n in('yel','yel2') else .7),col,(.128,.074,.048));pr=mth('MULTIPLY',mth('SUBTRACT',S(nz(6.2,9),.578,.590),S(nz(6.2,9),.590,.602),True),S(nz(1.9,3),.44,.54));col=mix(mth('MULTIPLY',pr,.38),col,(.20,.21,.22))
                sk=mth('MULTIPLY',S(nz(7,3,(3.4,3.4,.42)),.690,.700),S(nz(3.1,3),.52,.60));col=mix(mth('MULTIPLY',sk,.6),col,(.035,.032,.030))
            sp=mth('MULTIPLY',S(nz(62,3),.66,.70),S(mid,.40,.55));col=mix(mth('MULTIPLY',sp,.75*k),col,(.045,.024,.014))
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
single(A,'armor_mat')
E={}
for n in names:e=D.objects.new(n,None);C.scene.collection.objects.link(e);E[n]=e
for n,(p,par) in PIV.items():
    if par:E[n].parent=E[par];E[n].location=V(p)-V(PIV[par][0])
    else:E[n].location=V(p)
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
bpy.ops.export_scene.gltf(filepath=f'{out}/raw.glb',export_format='GLB',export_apply=False,export_yup=True,export_cameras=False,export_lights=False,export_animations=False)
print('ALL',time.time()-T,os.path.getsize(f'{out}/raw.glb')/1e6)
