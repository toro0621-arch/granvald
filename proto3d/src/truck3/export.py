"""まとめる→UV→焼き込み→GLB。 python export.py 出力フォルダ 色の大きさ 影の大きさ サンプル"""
import sys,os,time
from shot import *
import numpy as np
out,SZ,SO,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);os.makedirs(out,exist_ok=True);T=time.time()
CP=build()
FLAT=('dark','pane','orng','whit','redl','lens','chrom','steel')
PR.update({'tire':(.95,0),'body':(.56,.30),'bodyD':(.56,.30),'rearD':(.56,.30),'body2':(.60,.32),'iron':(.58,.50),'pane':(.30,.1),'hose':(.78,0),'gun':(.50,.55)})
t=lambda v:tuple(v)
import gun as GN
PIV={'body':((0,0,0),None),'crane':(t(P(1112,490)),'body'),'turret':(t(GN.G(755,330)),'body'),'gun':(t(GN.G(742,158)),'turret'),'wheel':(t(P(405,785,258)),'body')}
names=list(PIV);dg=C.evaluated_depsgraph_get()
SCA={'body':1,'crane':1.05,'turret':1.5,'gun':1.7,'wheel':1.25};LOW={'under':.55,'tank':.8,'hose':.6,'dark':.4,'wire':.35}
for o in PARTS:
    n=D.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=n;m=n.materials[0].name
    k=len(n.polygons)
    if 'tone' not in n.attributes:q=n.attributes.new('tone','FLOAT_COLOR','CORNER');q.data.foreach_set('color',[1.0]*(4*len(n.loops)))
    q=n.attributes.new('bid','INT','FACE');q.data.foreach_set('value',[names.index(o['bone'])]*k)
    q=n.attributes.new('usc','FLOAT','FACE');q.data.foreach_set('value',[SCA[o['bone']]*LOW.get(m,1)]*k)
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in PARTS];C.view_layer.objects.active=PARTS[0];bpy.ops.object.join();A=PARTS[0];A.name='armor'
if 'UVMap' not in A.data.uv_layers:A.data.uv_layers.new(name='UVMap')
A.data.uv_layers.active=A.data.uv_layers['UVMap'];A.data.uv_layers['UVMap'].active_render=True
def edit(*fs):
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT')
    for f in fs:f()
    bpy.ops.object.mode_set(mode='OBJECT')
edit(lambda:bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0008,area_weight=0,correct_aspect=True,scale_to_bounds=False))
U_=np.zeros(len(A.data.polygons),np.float32);A.data.attributes['usc'].data.foreach_get('value',U_);LT=np.zeros(len(A.data.polygons),int);A.data.polygons.foreach_get('loop_total',LT)
uv=np.zeros(len(A.data.loops)*2,np.float32);UL=A.data.uv_layers.active.data;UL.foreach_get('uv',uv);uv=uv.reshape(-1,2)*np.repeat(U_,LT)[:,None];UL.foreach_set('uv',uv.astype(np.float32).ravel())
edit(lambda:bpy.ops.uv.select_all(action='SELECT'),lambda:bpy.ops.uv.pack_islands(margin=.0008,rotate=True,scale=True))
UL=A.data.uv_layers.active.data;UL.foreach_get('uv',(q:=np.zeros(len(A.data.loops)*2,np.float32)));Q=q.reshape(-1,2);print('uv',time.time()-T,len(A.data.polygons),Q.min(),Q.max(),flush=True)
ic=D.images.new('col',SZ,SZ);io=D.images.new('orm',SO,SO);io.colorspace_settings.name='Non-Color'
s=C.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=SPP;s.render.bake.margin=5;s.render.bake.use_clear=True
def nodes(m,mode):
    m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes;L=nt.links;n=m.name;c=COL['body2' if n=='rearD' else n];ro,me=PR[n]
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
    flat=n in FLAT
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
    dust=mth('MULTIPLY',S(z,1.9,0),mth('ADD',.70,mth('MULTIPLY',S(big,.3,.7),.30)),True)
    if flat or n in('steel','chrom','brass','tire','hose','wood'):edge=mth('MULTIPLY',edge,.10 if n in('tire','hose') else .3);wide=mth('MULTIPLY',wide,0);chip=mth('MULTIPLY',chip,0);scratch=mth('MULTIPLY',scratch,0)
    if n=='dark':dust=mth('MULTIPLY',dust,0)
    if n in('body2','under','rim'):edge=mth('MULTIPLY',edge,.5)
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
        
        if n in('bodyD','rearD'):
            ye,wh=dec_nodes(N,L);q=ml.outputs[0]
            for f_,cc in((ye,COL['ylw']),(wh,(.26,.27,.26))):
                k_=new('ShaderNodeVectorMath',operation='SCALE');k_.inputs[0].default_value=cc;L.new(v,k_.inputs['Scale']);q=mix(f_,q,k_.outputs[0])
            a=type('o',(),{'outputs':[q]})()
        lum=sum(c)/3;pale=tuple(q*.55+lum*.45+.050 for q in c);bare=(.27,.245,.215) if 0 else (.21,.205,.195)
        col=mix(mth('MULTIPLY',wide,.40),a.outputs[0],pale)
        col=mix(mth('MULTIPLY',dust,.20),col,(.125,.130,.132))
        # すき間にたまった黒い汚れ
        grime=mth('MULTIPLY',S(ao(.07,k=10),.72,.30),.62) if not flat else mth('ADD',0,0)
        col=mix(grime,col,(.010,.010,.011));col=mix(worn,col,bare)
        if not flat:   # さび・こげ・雨だれ
            k=dict(iron=1,hub=1,pipe=1.2,tank=1,under=.55,body=.42,bodyD=.42,body2=.42,rearD=.42,rim=.6,gun=.35,oliv=.75).get(n,0)
            if k:
                rn_=nz(17,8);rz_=nz(4.2,5);st_=nz(9,5,(1,1,.07));out2=mth('MAXIMUM',zone,S(ao(.06,k=8),.80,.42))
                ru=mth('MULTIPLY',mth('MULTIPLY',S(rn_,.47,.60),S(rz_,.42,.60)),mth('ADD',.22,mth('MULTIPLY',out2,1.0)),True)
                col=mix(mth('MULTIPLY',mth('MULTIPLY',S(st_,.46,.70),S(big,.32,.62)),.42*min(1,k)),col,(.034,.029,.025))
                col=mix(mth('MULTIPLY',ru,min(.9,.85*k)),col,(.110,.048,.022))
                col=mix(mth('MULTIPLY',mth('MULTIPLY',S(strk,.52,.70),S(mid,.42,.62)),.20),col,(.135,.132,.125))
            if n in('tire','rim','hub','under','iron','tank'):
                mud=mth('MULTIPLY',S(nz(3.4,7),.38,.66),mth('MULTIPLY',S(z,1.7,.2),.34 if n!='tire' else .26));col=mix(mud,col,(.120,.105,.084))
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
bpy.ops.wm.save_as_mainfile(filepath=f'{out}/baked.blend')
for a in('tone','usc','edge'):
    if a in A.data.attributes:A.data.attributes.remove(A.data.attributes[a])
m=D.materials.new('armor_mat');A.data.materials.clear();A.data.materials.append(m);A.data.polygons.foreach_set('material_index',[0]*len(A.data.polygons))
for o in CP:D.objects.remove(o)
E={}
for n in names:e=D.objects.new(n,None);C.scene.collection.objects.link(e);E[n]=e
for n,(p,par) in PIV.items():
    if par:E[n].parent=E[par];E[n].location=V(p)-V(PIV[par][0])
    else:E[n].location=V(p)
ids=np.zeros(len(A.data.polygons),int);A.data.attributes['bid'].data.foreach_get('value',ids)
for i,n in enumerate(names):
    q=A.copy();q.data=A.data.copy();q.name='m_'+n;C.scene.collection.objects.link(q)
    bpy.ops.object.select_all(action='DESELECT');q.select_set(True);C.view_layer.objects.active=q
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.object.mode_set(mode='OBJECT');q.data.polygons.foreach_set('select',ids!=i);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.delete(type='FACE');bpy.ops.object.mode_set(mode='OBJECT')
    q.data.attributes.remove(q.data.attributes['bid']);q.data.transform(M.Translation(-V(PIV[n][0])));q.parent=E[n];q.location=(0,0,0)
D.objects.remove(A)
W=[(p-V(PIV['body'][0])) for p in wpos()];print('WHEELS',[[round(p.x,4),round(p.z,4),round(-p.y,4)] for p in W])
bpy.ops.export_scene.gltf(filepath=f'{out}/raw.glb',export_format='GLB',export_apply=False,export_yup=True,export_cameras=False,export_lights=False,export_animations=False)
print('ALL',time.time()-T,os.path.getsize(f'{out}/raw.glb')/1e6)
