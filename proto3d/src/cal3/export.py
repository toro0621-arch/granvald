"""まとめる→UV→焼き込み→GLB。 python export.py 出力フォルダ 色の大きさ 影の大きさ サンプル"""
import sys,time,random,os
from model import *
out,SZ,SO,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);T=time.time()
build()
PIV={'body':((0,-.05,3.95),'hip'),'hip':((0,-.08,3.3),None),'head':((0,-.10,4.95),'body'),'sword':((.70,-.1,3.7),'hip'),'mg':((-.62,.4,4.7),'body')}
for q,g in(('R',1),('L',-1)):
    for b,p,a in(('shoulder',(-.62,0,4.74),'body'),('arm',(-.80,.0,4.74),'body'),('fore',(-.90,.015,4.0),'arm_'),('hand',(-1.165,-.10,3.10),'fore_'),('thigh',(-.44,-.10,3.14),'hip'),('shin',(-.62,0,2.175),'thigh_'),('foot',(-.94,.0,.50),'shin_')):PIV[f'{b}_{q}']=((p[0]*g,p[1],p[2]),a+(q if a.endswith('_') else ''))
PIV['cskirt']=((0,-.525,3.72),'hip')
for q,g in(('R',1),('L',-1)):PIV['fskirt_'+q]=((-.33*g,-.5275,3.655),'hip');PIV['sskirt_'+q]=((-.468*g,-.16,3.735),'hip')
PIV['rifle']=((-1.215,-.235,2.89),'hand_R');PIV['shield']=((1.13,-.06,3.62),'fore_L')
names=list(PIV)
dg=C.evaluated_depsgraph_get()
def app(o):
    n=D.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=n
    a=n.attributes.new('bid','INT','FACE');a.data.foreach_set('value',[names.index(o['bone'])]*len(n.polygons))
rn=random.Random(3);hair=[];glow=[];arm_=[]
for o in PARTS:
    app(o);m=o.data.materials[0].name
    if m=='white':
        a=o.data.color_attributes.new('Color','FLOAT_COLOR','POINT');k=rn.uniform(.80,1);n=len(o.data.vertices)
        for i,v in enumerate(a.data):
            t=i/n;q=k*(.62+.38*min(1,t*3.2))*(1-.10*max(0,t-.7)/.3);q*=.88;v.color=(q*.98,q*.99,q,1)
        hair.append(o)
    elif m=='glow':glow.append(o)
    else:arm_.append(o)
def join(L,n):
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in L];C.view_layer.objects.active=L[0];bpy.ops.object.join();L[0].name=n;return L[0]
A=join(arm_,'armor');H=join(hair,'hair');G=join(glow,'glow')
bpy.ops.object.select_all(action='DESELECT');A.select_set(True);C.view_layer.objects.active=A
if not A.data.uv_layers:A.data.uv_layers.new(name='UVMap')
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0016,area_weight=0,correct_aspect=True,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
import numpy as np
# 顔・胸・盾は、絵を細かくする
F_=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',F_);LT=np.zeros(len(A.data.polygons),int);A.data.polygons.foreach_get('loop_total',LT)
SC=np.ones(len(names));SC[names.index('head')]=2.3;SC[names.index('shield')]=1.25;SC[names.index('body')]=1.25;SC[names.index('mg')]=.8
uv=np.zeros(len(A.data.loops)*2,np.float32);UL=A.data.uv_layers.active.data;UL.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(SC[F_],LT)[:,None];UL.foreach_set('uv',uv.astype(np.float32).ravel())
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.pack_islands(margin=.0014,rotate=True,scale=True);bpy.ops.object.mode_set(mode='OBJECT')
UL=A.data.uv_layers.active.data;UL.foreach_get('uv',(q:=np.zeros(len(A.data.loops)*2,np.float32)));print('uvrange',q.min(),q.max())
print('uv',time.time()-T,len(A.data.polygons),flush=True)
PR={'navy':(.40,.35),'navy2':(.48,.35),'gold':(.33,.90),'gun':(.42,.60),'rifle':(.50,.45),'rifle2':(.56,.35),'steel':(.24,.95),'steel2':(.36,.9),'olive':(.55,.10),'brown':(.62,0),'dark':(.8,0),'inner':(.52,.40)}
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
    big=nz(1.7);fine=nz(26,6);strk=nz(9,5,(1,1,.12))
    edge=mth('MULTIPLY',mth('SUBTRACT',1,ao(.035,True)),1.9,True);edge=mth('MULTIPLY',edge,mth('ADD',.45,mth('MULTIPLY',mth('SUBTRACT',fine,.42),3.2)),True)
    if n in('dark','steel','steel2'):edge=mth('MULTIPLY',edge,0)
    chip=mth('MULTIPLY',mth('SUBTRACT',fine,.70),9,True)
    em=new('ShaderNodeEmission');o=new('ShaderNodeOutputMaterial');L.new(em.outputs[0],o.inputs[0])
    if mode=='c':
        var=mth('ADD',.80,mth('ADD',mth('MULTIPLY',big,.26),mth('MULTIPLY',strk,.16)));cav=mth('ADD',.42,mth('MULTIPLY',ao(.13),.58));v=mth('MULTIPLY',var,cav)
        a=new('ShaderNodeVectorMath',operation='SCALE');a.inputs[0].default_value=c;L.new(v,a.inputs['Scale'])
        e=[min(.9,q*(1.5 if n in('gold','steel') else 2.4)+(.02 if n not in('gold','steel') else 0)) for q in c]
        w=mth('ADD',mth('MULTIPLY',edge,.62 if n!='gold' else .5),mth('MULTIPLY',chip,.10),True)
        mx=new('ShaderNodeMix',data_type='RGBA');L.new(w,mx.inputs['Factor']);L.new(a.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*e,1);L.new(mx.outputs[2],em.inputs[0])
    else:
        cb=new('ShaderNodeCombineColor');L.new(ao(1.1,k=10),cb.inputs[0]);L.new(mth('ADD',ro-.13,mth('SUBTRACT',mth('ADD',mth('MULTIPLY',big,.14),mth('MULTIPLY',strk,.14)),mth('MULTIPLY',edge,.10)),True),cb.inputs[1]);L.new(mth('ADD',me,mth('MULTIPLY',edge,.25 if n not in('dark','brown') else 0),True),cb.inputs[2]);L.new(cb.outputs[0],em.inputs[0])
    im=new('ShaderNodeTexImage');im.image=ic if mode=='c' else io;nt.nodes.active=im;im.select=True
for mode,im,f in(('c',ic,'color'),('o',io,'orm')):
    for m in {m for m in A.data.materials}:nodes(m,mode)
    bpy.ops.object.bake(type='EMIT');im.filepath_raw=f'{out}/{f}.png';im.file_format='PNG';im.save();print(f,time.time()-T,flush=True)
# 部位ごとに分けて、関節つきの入れ子にする
def single(o,n):
    m=D.materials.new(n);m.use_nodes=True;o.data.materials.clear();o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons));return m
for o,n in((A,'armor_mat'),(H,'hair_mat'),(G,'glow_mat')):single(o,n)
E={}
for n in names:e=D.objects.new(n,None);C.scene.collection.objects.link(e);E[n]=e
for n,(p,par) in PIV.items():
    if par:E[n].parent=E[par];E[n].location=V(p)-V(PIV[par][0])
    else:E[n].location=V(p)
def give(o,b):o.data.transform(M.Translation(-V(PIV[b][0])));o.parent=E[b];o.location=(0,0,0)
ids=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',ids)
for i,n in enumerate(names):
    if not (ids==i).any():continue
    q=A.copy();q.data=A.data.copy();q.name='m_'+n;C.scene.collection.objects.link(q);bm=bmesh.new();cn=None
    # 面を消しても角の向きを残すため、編集操作で消す
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);C.view_layer.objects.active=q
    q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.object.mode_set(mode='OBJECT');q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.delete(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
    q.data.attributes.remove(q.data.attributes['bid']);give(q,n)
D.objects.remove(A)
for o in(H,G):o.data.attributes.remove(o.data.attributes['bid']);give(o,'head')
bpy.ops.export_scene.gltf(filepath=f'{out}/raw.glb',export_format='GLB',export_apply=False,export_yup=True,export_cameras=False,export_lights=False,export_vertex_color='ACTIVE',export_animations=False)
print('ALL',time.time()-T,os.path.getsize(f'{out}/raw.glb')/1e6)
