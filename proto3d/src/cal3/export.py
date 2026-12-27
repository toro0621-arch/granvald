"""まとめる→UV→焼き込み→GLB。 python export.py 出力フォルダ 色の大きさ 影の大きさ サンプル"""
import sys,time,random,os
from model import *
out,SZ,SO,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);T=time.time()
build()
from rig import PIV
names=list(PIV)
dg=C.evaluated_depsgraph_get()
def app(o):
    n=D.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=n
    a=n.attributes.new('bid','INT','FACE');a.data.foreach_set('value',[names.index(o['bone'])]*len(n.polygons))
rn=random.Random(3);hair=[];glow=[];arm_=[];dec=[]
for o in PARTS:
    app(o);m=o.data.materials[0].name
    dm=sorted(o.dimensions);th=0 if m in('dark','glow','decal') else min(1,.18+dm[1]*1.5) if dm[0]>.03 else (.35 if dm[1]>.09 else 0)
    if m!='white':
        a=o.data.color_attributes.new('Color','FLOAT_COLOR','CORNER');ei=[k for k,q in enumerate(o.data.materials) if q.name=='edge'];kk=[];[kk.extend([th,1. if p.material_index in ei else 0.,{'fnavy':1.,'navy':1.,'navy2':1.,'gun':.6}.get(m,.3),1.]*len(p.vertices)) for p in o.data.polygons];a.data.foreach_set('color',kk)
    if m=='white':
        a=o.data.color_attributes.new('Color','FLOAT_COLOR','POINT');k=rn.uniform(.80,1);n=len(o.data.vertices)
        for i,v in enumerate(a.data):
            t=i/n;q=(.45+.55*(k-.8)/.2)*(.45+.55*min(1,t*2.6))*(1-.28*max(0,t-.6)/.4);q*=(.80,1.,.86,1.,.80,1.,.86,1.)[i%8];v.color=(q*.70,q*.685,q*.61,1)
        hair.append(o)
    elif m=='glow':glow.append(o)
    elif m=='decal':o.hide_render=True;dec.append(o)
    else:arm_.append(o)
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in L];C.view_layer.objects.active=L[0];bpy.ops.object.join();L[0].name=n;return L[0]
A=join(arm_,'armor');H=join(hair,'hair');G=join(glow,'glow');DC=join(dec,'dec');DC.hide_render=True
bpy.ops.object.select_all(action='DESELECT');A.select_set(True);C.view_layer.objects.active=A
if not A.data.uv_layers:A.data.uv_layers.new(name='UVMap')
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
import numpy as np
# 顔・胸・盾は、絵を細かくする
F_=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',F_);LT=np.zeros(len(A.data.polygons),int);A.data.polygons.foreach_get('loop_total',LT)
SC=np.ones(len(names));SC[names.index('head')]=2.3;SC[names.index('shield')]=1.25;SC[names.index('body')]=1.5;SC[names.index('mg')]=.8
uv=np.zeros(len(A.data.loops)*2,np.float32);UL=A.data.uv_layers.active.data;UL.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(SC[F_],LT)[:,None];UL.foreach_set('uv',uv.astype(np.float32).ravel())
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=.0014,rotate=True,scale=True);bpy.ops.object.mode_set(mode='OBJECT')
UL=A.data.uv_layers.active.data;UL.foreach_get('uv',(q:=np.zeros(len(A.data.loops)*2,np.float32)));print('uvrange',q.min(),q.max())
print('uv',time.time()-T,len(A.data.polygons),flush=True)
PR={'metal':(.46,.70),'fnavy':(.48,.32),'fgold':(.44,.80),'mount':(.50,.45),'navy':(.50,.30),'navy2':(.54,.30),'edge':(.46,.40),'decal':(.7,0),'gold':(.42,.80),'gun':(.50,.50),'rifle':(.58,.30),'rifle2':(.62,.25),'steel':(.36,.85),'steel2':(.45,.8),'olive':(.60,.08),'brown':(.66,0),'dark':(.9,0),'inner':(.58,.30)}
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
    big=nz(1.5,5);fine=nz(26,6);strk=nz(11,6,(1,1,.09));blot=nz(4.2,7);speck=nz(85,2)
    edge=mth('MULTIPLY',mth('SUBTRACT',1,ao(.007 if n[0]=='f' else .022,True)),1.7,True);edge=mth('MULTIPLY',edge,mth('ADD',.35,mth('MULTIPLY',mth('SUBTRACT',fine,.42),3.4)),True)
    if n in('dark','steel','steel2','decal','edge'):edge=mth('MULTIPLY',edge,0)
    warm=nz(7.5,4);brush=nz(5.5,5,(1,.35,1.6))
    # 斜めの細いすり傷
    s1=mth('MULTIPLY',mth('SUBTRACT',nz(9,3,(26,26,1.1)),.665),16,True);s2=mth('MULTIPLY',mth('SUBTRACT',nz(8,3,(1.4,24,20)),.675),16,True);scr=mth('MULTIPLY',mth('ADD',s1,s2,True),mth('MULTIPLY',mth('SUBTRACT',blot,.50),7,True))
    chip=mth('MULTIPLY',mth('SUBTRACT',speck,.735),14,True)
    def mix(f,a,b):
        q=new('ShaderNodeMix',data_type='RGBA');L.new(f,q.inputs['Factor'])
        for i,v in((6,a),(7,b)):
            if isinstance(v,tuple):q.inputs[i].default_value=(*v,1)
            else:L.new(v,q.inputs[i])
        return q.outputs[2]
    em=new('ShaderNodeEmission');o=new('ShaderNodeOutputMaterial');L.new(em.outputs[0],o.inputs[0])
    if mode=='c':
        paint=n in('metal','fnavy','navy','navy2','edge','gun','rifle','rifle2','olive','inner')
        b0=COL['navy'] if n=='edge' else c
        # 汚れ：灰緑のくすみ、茶色のにじみ、たての流れ
        col=mix(mth('MULTIPLY',mth('SUBTRACT',blot,.47),3.2 if paint else 1.2,True),b0,tuple(q*.62+w for q,w in zip(b0,(.026,.032,.042) if paint else (.03,.02,.008))))
        col=mix(mth('MULTIPLY',mth('SUBTRACT',big,.55),2.2,True),col,tuple(q*.75+w for q,w in zip(b0,(.016,.014,.013))))
        cv=ao(.11);cav=mth('SUBTRACT',1,cv,True)
        col=mix(mth('MULTIPLY',cav,1.25 if n!='decal' else 0,True),col,(.011,.0085,.0065) if n not in('gold','fgold') else (.060,.030,.010))
        e=tuple(min(.9,q*(1.45 if n in('gold','fgold') else 2.6)+(.03 if n not in('gold','fgold') else 0)) for q in c)
        if paint:e=mix(mth('MULTIPLY',mth('SUBTRACT',warm,.52),9,True),e,(.200,.135,.080))      # 角の擦れは所どころ茶色
        col=mix(mth('MULTIPLY',edge,.62),col,e)
        if paint:col=mix(mth('MULTIPLY',scr,.42),col,(.17,.19,.22))
        if paint:col=mix(mth('MULTIPLY',chip,.5),col,(.17,.18,.18))
        sc=new('ShaderNodeVectorMath',operation='SCALE');L.new(col,sc.inputs[0]);L.new(mth('ADD',.36,mth('ADD',mth('ADD',mth('MULTIPLY',strk,.26),mth('MULTIPLY',big,.52)),mth('MULTIPLY',brush,.50))),sc.inputs['Scale']);L.new(sc.outputs[0],em.inputs[0])
    else:
        cb=new('ShaderNodeCombineColor');L.new(ao(1.1,k=10),cb.inputs[0]);L.new(mth('ADD',ro-.20,mth('SUBTRACT',mth('ADD',mth('MULTIPLY',blot,.24),mth('MULTIPLY',strk,.16)),mth('MULTIPLY',edge,.06)),True),cb.inputs[1]);L.new(mth('ADD',me,mth('MULTIPLY',edge,.25 if n not in('dark','brown') else 0),True),cb.inputs[2]);L.new(cb.outputs[0],em.inputs[0])
    im=new('ShaderNodeTexImage');im.image=ic if mode=='c' else io;nt.nodes.active=im;im.select=True
# 動く部品どうしの影が焼き付かないよう、部位ごとに離して焼く
keep={'body','hip','head','shoulder_R','shoulder_L'};OFS=np.array([0. if n in keep else 14.*(k+1) for k,n in enumerate(names)])
def apart(sg):
    n=len(A.data.vertices);vb=np.zeros(n,int);lv=np.zeros(len(A.data.loops),int);A.data.loops.foreach_get('vertex_index',lv);vb[lv]=np.repeat(F_,LT)
    co=np.zeros(n*3,np.float32);A.data.vertices.foreach_get('co',co);co=co.reshape(-1,3);co[:,0]+=sg*OFS[vb];A.data.vertices.foreach_set('co',co.ravel());A.data.update()
H.hide_render=G.hide_render=True;apart(1)
for mode,im,f in(('c',ic,'color'),('o',io,'orm')):
    for m in {m for m in A.data.materials}:nodes(m,mode)
    bpy.ops.object.bake(type='EMIT');im.filepath_raw=f'{out}/{f}.png';im.file_format='PNG';im.save();print(f,time.time()-T,flush=True)
apart(-1);H.hide_render=G.hide_render=False
# 部位ごとに分けて、関節つきの入れ子にする
def single(o,n):
    m=D.materials.new(n);m.use_nodes=True;o.data.materials.clear();o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));return m
for o,n in((A,'armor_mat'),(H,'hair_mat'),(G,'glow_mat'),(DC,'decal_mat')):single(o,n)
E={}
for n in names:e=D.objects.new(n,None);C.scene.collection.objects.link(e);E[n]=e
for n,(p,par) in PIV.items():
    if par:E[n].parent=E[par];E[n].location=V(p)-V(PIV[par][0])
    else:E[n].location=V(p)
def give(o,b):o.data.transform(M.Translation(-V(PIV[b][0])));o.parent=E[b];o.location=(0,0,0)
ids=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',ids)
A0=A
for A,pre,i,n in [(o,p,i,n) for o,p in((A0,'m_'),(DC,'d_')) for i,n in enumerate(names)]:
    ids=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',ids)
    if not (ids==i).any():continue
    q=A.copy();q.data=A.data.copy();q.hide_render=False;q.name=pre+n;C.scene.collection.objects.link(q);bm=bmesh.new();cn=None
    # 面を消しても角の向きを残すため、編集操作で消す
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);C.view_layer.objects.active=q
    q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.object.mode_set(mode='OBJECT');q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.delete(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
    q.data.attributes.remove(q.data.attributes['bid']);give(q,n)
D.objects.remove(A0);D.objects.remove(DC)
for o in(H,G):o.data.attributes.remove(o.data.attributes['bid']);give(o,'head')
bpy.ops.export_scene.gltf(filepath=f'{out}/raw.glb',export_format='GLB',export_apply=False,export_yup=True,export_cameras=False,export_lights=False,export_vertex_color='ACTIVE',export_animations=False)
print('ALL',time.time()-T,os.path.getsize(f'{out}/raw.glb')/1e6)
