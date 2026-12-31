"""戦闘の背景・遠い山なみ（磨き直し）。python mts3.py サンプル 倍率 [x0 x1] → mz/N3_f.png
地形は数式で作り、雨水で削って尾根と谷を出す。左右はつながる（周期4000）。1単位＝戦闘画面の1ドット。"""
import sys,math,random,os,numpy as np,numba as nb
sm=int(sys.argv[1]); RS=float(sys.argv[2]); X0,X1=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,4000)
NX,NY,CS=2000,1100,2.0; rg=np.random.default_rng(11)
yy,xx=np.mgrid[0:NY,0:NX].astype('f4')*CS
def per(f,sd,x=None,y=None):      # x方向にくり返すパーリンノイズ（1マス＝4000/f）
    x=xx if x is None else x; y=yy if y is None else y; f=int(f); u=x*f/4000; v=y*f/4000; r=np.random.default_rng(sd); m=int(v.max())+3; a=r.uniform(0,2*np.pi,(m,f)); gx,gy=np.cos(a),np.sin(a)
    i=np.floor(u).astype(int); j=np.floor(v).astype(int); s=u-i; t=v-j; j=np.clip(j,0,m-2); F=lambda q:q*q*q*(q*(q*6-15)+10)
    d=lambda di,dj:gx[j+dj,(i+di)%f]*(s-di)+gy[j+dj,(i+di)%f]*(t-dj)
    A=d(0,0)+(d(1,0)-d(0,0))*F(s); B=d(0,1)+(d(1,1)-d(0,1))*F(s); return ((A+(B-A)*F(t))*1.5).astype('f4')
def fbm(f,n,sd,**k): return sum(per(f*2**i,sd+i,**k)*.5**i for i in range(n))
def ridge(f,n,sd,**k):
    o=0;w=1;am=1
    for i in range(n): r=1-np.abs(per(f*2**i,sd+i,**k)); r=r*r*w; o=o+r*am; w=np.clip(r*1.6,0,1); am*=.5
    return o/1.9
F='/tmp/mts3.npz'
if not os.path.exists(F):
    wx=xx+70*fbm(6,3,50); wy=yy+70*fbm(6,3,60); wy=np.clip(wy,0,None)
    B=lambda c,w:np.exp(-((yy-c)/w)**2)
    rd=ridge(5,8,1,x=wx%4000,y=wy); rd2=ridge(7,8,21,x=wx%4000,y=wy); lo=fbm(3,2,80); pk=np.clip(.62+.75*lo,.25,1.25)
    H=B(1200,400)*pk*600*np.clip(rd-.12,0,None)**1.05 + B(1950,360)*(1.35-.5*pk)*560*np.clip(rd2-.1,0,None)**1.05 + B(520,240)*(70+95*np.clip(fbm(6,4,90)+.35,0,1)+45*ridge(12,5,33)) + 8*fbm(20,4,99)
    H=np.maximum(H,0)*np.clip((yy-60)/260,0,1)**1.2
    @nb.njit(fastmath=True)
    def ero(H,n,sd):
        np.random.seed(sd); ny,nx=H.shape
        for _ in range(n):
            x=np.random.random()*nx; y=np.random.random()*(ny-3)+1; dx=dy=0.; v=1.; w=1.; s=0.
            for k in range(70):
                i=int(x); j=int(y); fx=x-i; fy=y-j; i%=nx; i1=(i+1)%nx
                if j<1 or j>ny-3: break
                a=H[j,i];b=H[j,i1];c=H[j+1,i];d=H[j+1,i1]; gx=(b-a)*(1-fy)+(d-c)*fy; gy=(c-a)*(1-fx)+(d-b)*fx; h=a*(1-fx)*(1-fy)+b*fx*(1-fy)+c*(1-fx)*fy+d*fx*fy
                dx=dx*.08-gx*.92; dy=dy*.08-gy*.92; l=math.sqrt(dx*dx+dy*dy)
                if l<1e-6: break
                dx/=l;dy/=l;x2=(x+dx)%nx;y2=y+dy; i2=int(x2);j2=int(y2)
                if j2<1 or j2>ny-3: break
                fx2=x2-i2;fy2=y2-j2;i2%=nx;i3=(i2+1)%nx; h2=H[j2,i2]*(1-fx2)*(1-fy2)+H[j2,i3]*fx2*(1-fy2)+H[j2+1,i2]*(1-fx2)*fy2+H[j2+1,i3]*fx2*fy2; dh=h2-h
                cp=max(-dh,.02)*v*w*2.2
                if s>cp or dh>0:
                    q=min(dh,s) if dh>0 else (s-cp)*.25; s-=q; H[j,i]+=q*(1-fx)*(1-fy);H[j,i1]+=q*fx*(1-fy);H[j+1,i]+=q*(1-fx)*fy;H[j+1,i1]+=q*fx*fy
                else:
                    q=min((cp-s)*.32,-dh); s+=q
                    for jj in range(-1,3):
                        for ii in range(-1,3):
                            H[min(max(j+jj,0),ny-1),(i+ii)%nx]-=q*(.0625 if (jj in(-1,2) or ii in(-1,2)) else .0625)
                v=math.sqrt(max(0.,v*v-dh*.6)); w*=.985; x=x2;y=y2
        return H
    H=ero(H.astype('f8'),900000,5)
    @nb.njit
    def therm(H,n,t):      # 急すぎる斜面をくずす
        ny,nx=H.shape
        for _ in range(n):
            for j in range(1,ny-1):
                for i in range(nx):
                    for a,b in((0,1),(1,0),(0,-1),(-1,0)):
                        k=(i+b)%nx; d=H[j,i]-H[j+a,k]
                        if d>t: H[j,i]-=(d-t)*.25; H[j+a,k]+=(d-t)*.25
        return H
    H=therm(H,60,2.0*1.45); np.savez_compressed(F,H=H.astype('f4'))
H=np.load(F)['H']; H=H+ (3*fbm(160,3,200)+15*ridge(34,6,210))*np.clip(H/120,0,1)
print('高さ',H.max(),flush=True)
gx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*CS); gy=np.gradient(H,CS,axis=0); nz=1/np.sqrt(1+gx*gx+gy*gy)
n1=fbm(40,4,300); n2=fbm(14,3,310)
ss=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
snow=ss(185,275,H+50*n1+35*n2)*ss(.46,.60,nz+.10*n1+np.clip((H-250)/900,0,.2)); veg=ss(175,95,H+40*n1)*ss(.60,.74,nz+.12*n1); forest=ss(-.18,.05,n2+.25*n1)*veg*ss(150,95,H+30*n1)*ss(110,260,yy+90*n2)
import bpy; sys.path.insert(0,'/home/claude/proto'); sys.argv=['x','','','','']
from mech import *
reset(); MATS.clear(); cam=scene((int((X1-X0)*RS),int(760*RS)),max(X1-X0,760),3.0,sm,(0,0,0))
C.scene.cycles.max_bounces=3
SKY=(.62,.73,.84)
def haze(m,out,a=2600,p=1.15,mx=.80):      # 奥ほど空の色にとける。低い所ほど濃い
    N=m.node_tree.nodes;L=m.node_tree.links;g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0])
    d=N.new('ShaderNodeMapRange');d.inputs[1].default_value=100;d.inputs[2].default_value=a;d.inputs[3].default_value=.04;d.inputs[4].default_value=.60;L.new(s.outputs[1],d.inputs[0])
    z=N.new('ShaderNodeMapRange');z.inputs[1].default_value=0;z.inputs[2].default_value=300;z.inputs[3].default_value=1.35;z.inputs[4].default_value=.72;L.new(s.outputs[2],z.inputs[0])
    q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.use_clamp=True;L.new(d.outputs[0],q.inputs[0]);L.new(z.outputs[0],q.inputs[1])
    e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*SKY,1);x=N.new('ShaderNodeMixShader');L.new(q.outputs[0],x.inputs[0]);L.new(out,x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],[n for n in N if n.type=='OUTPUT_MATERIAL'][0].inputs[0])
m=D.materials.new('mt'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.1
at=N.new('ShaderNodeVertexColor'); at.layer_name='c'; sp=N.new('ShaderNodeSeparateColor'); L.new(at.outputs[0],sp.inputs[0]); ge=N.new('ShaderNodeNewGeometry')
def noi(sc,dt,ro,sv=None):
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=dt; n.inputs['Roughness'].default_value=ro
    if sv: mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=sv; mp.inputs['Rotation'].default_value=(.35,.45,0); L.new(ge.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector'])
    else: L.new(ge.outputs['Position'],n.inputs['Vector'])
    return n
def ramp(n,cs):
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position,e[0].color=cs[0][0],(*cs[0][1],1); e[1].position,e[1].color=cs[-1][0],(*cs[-1][1],1)
    for p,c in cs[1:-1]: q=e.new(p); q.color=(*c,1)
    L.new(n.outputs[0],r.inputs[0]); return r
def mix(f,a,c): x=N.new('ShaderNodeMix'); x.data_type='RGBA'; L.new(f,x.inputs[0]); L.new(a,x.inputs[6]); L.new(c,x.inputs[7]); return x.outputs[2]
st=noi(.11,9,.70,(1.5,1.5,.42)); rk=ramp(st,[(.30,(.050,.048,.052)),(.45,(.135,.125,.12)),(.57,(.24,.22,.20)),(.72,(.40,.37,.33))])
gr=ramp(noi(.045,8,.65),[(.32,(.050,.085,.030)),(.52,(.105,.150,.050)),(.70,(.19,.20,.085))]); fl=ramp(noi(.2,5,.7),[(.35,(.018,.040,.018)),(.65,(.050,.085,.032))]); sw=ramp(noi(.03,4,.5),[(.3,(.74,.79,.87)),(.7,(.90,.92,.95))])
c=mix(sp.outputs[1],rk.outputs[0],gr.outputs[0]); c=mix(sp.outputs[2],c,fl.outputs[0]); c=mix(sp.outputs[0],c,sw.outputs[0]); L.new(c,b.inputs['Base Color'])
bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.85; bp.inputs['Distance'].default_value=11; iv=N.new('ShaderNodeMath'); iv.operation='MULTIPLY_ADD'; iv.inputs[1].default_value=-.8; iv.inputs[2].default_value=1; L.new(sp.outputs[0],iv.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(st.outputs[0],mu.inputs[0]); L.new(iv.outputs[0],mu.inputs[1]); L.new(mu.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
haze(m,b.outputs[0])
# 地形（左右に少し余分をつける）
lo,hi=int((X0-500)/CS),int((X1+500)/CS); ix=np.arange(lo,hi+1); iw=ix%NX; Hm=H[:,iw]; n_x=len(ix); X,Y=np.meshgrid(ix*CS,np.arange(NY)*CS); vs=np.stack([X,Y,Hm],-1).reshape(-1,3).astype('f4')
a=(np.arange(NY-1)[:,None]*n_x+np.arange(n_x-1)).ravel(); q=np.stack([a,a+1,a+n_x+1,a+n_x],1).astype('i4')
me=D.meshes.new('mt'); me.vertices.add(len(vs)); me.vertices.foreach_set('co',vs.ravel()); me.loops.add(q.size); me.loops.foreach_set('vertex_index',q.ravel()); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start',np.arange(len(q),dtype='i4')*4); me.polygons.foreach_set('use_smooth',np.ones(len(q),bool)); me.update()
ca=me.color_attributes.new('c','FLOAT_COLOR','POINT'); cc=np.stack([snow[:,iw],veg[:,iw],forest[:,iw],np.ones_like(Hm)],-1).astype('f4'); ca.data.foreach_set('color',cc.ravel()); me.materials.append(m); o=D.objects.new('mt',me); C.scene.collection.objects.link(o)
# 森の木（小さい針葉樹・広葉樹を、森の所に植える）
tm=[]
for k,(c1) in enumerate(((.020,.050,.022),(.032,.068,.026),(.055,.090,.030))):
    t=D.materials.new('t%d'%k); t.use_nodes=True; tb=t.node_tree.nodes['Principled BSDF']; tb.inputs['Base Color'].default_value=(*c1,1); tb.inputs['Roughness'].default_value=1; tb.inputs['Specular IOR Level'].default_value=0; haze(t,tb.outputs[0]); tm.append(t)
def con(h,sd,k):
    r=random.Random(sd); vs=[];fs=[]
    for l in range(6):
        z0=h*(.10+l*.145); R=h*.24*(1-l/6.3)*r.uniform(.9,1.1); n=9; b0=len(vs); vs.append((0,0,z0+h*.26)); vs+=[(math.cos(q/n*6.283+l)*R*(1 if q%2 else .68),math.sin(q/n*6.283+l)*R*(1 if q%2 else .68),z0-r.uniform(0,.03)*h) for q in range(n)]; fs+=[(b0,b0+1+q,b0+1+(q+1)%n) for q in range(n)]
    me=D.meshes.new('c'); me.from_pydata(vs,[],fs); me.materials.append(tm[k]); return me
def bro(h,sd):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); o=C.object; from mathutils import noise
    for v in o.data.vertices: q=v.co.copy(); s=1+.38*noise.noise(q*1.6+V((sd,0,0)))+.25*noise.noise(q*4+V((sd,3,0))); v.co=V((q.x*h*.42*s,q.y*h*.42*s,h*.55+q.z*h*.42*s))
    me=o.data; D.objects.remove(o); me.materials.clear(); me.materials.append(tm[2]); return me
r=np.random.default_rng(4); sp_=[]; n=0
for k in range(9):
    h=[15,19,23,13,17,21,11,13,15][k]; me=con(h,k,k%2) if k<6 else bro(h,k); ch=D.objects.new('tr',me); C.scene.collection.objects.link(ch); want=12000 if k<6 else 6000
    px=r.integers(0,NX,want*6); py=(r.random(want*6)**1.4*650+20).astype(int); ok=(r.random(want*6)<forest[py,px]*1.25-.12)&(py*CS<1250); px,py=px[ok][:want],py[ok][:want]; pts=[]
    for sh in(-4000,0,4000):
        x=px*CS+r.random(len(px))*0+sh; u=(x>X0-120)&(x<X1+120); pts.append(np.stack([x[u],py[u]*CS,H[py[u],px[u]]-1],1))
    pts=np.concatenate(pts); me=D.meshes.new('p'); me.from_pydata([tuple(p) for p in pts.tolist()],[],[]); pa=D.objects.new('p',me); C.scene.collection.objects.link(pa); pa.instance_type='VERTS'; ch.parent=pa; n+=len(pts)
print('木',n,flush=True)
e=math.radians(3.0); zc=330/math.cos(e)-0; d=V((0,math.cos(e),-math.sin(e))); cam.location=V(((X0+X1)/2,0,(760/2-60)/math.cos(e)))-d*600; cam.data.clip_end=9000; cam.data.ortho_scale=max(X1-X0,760)
for o in D.objects:
    if o.type=='LIGHT' and o.data.use_shadow: o.rotation_euler=[math.radians(a) for a in(56,0,-48)]; o.data.energy=4.6; o.data.angle=math.radians(1.2)
C.scene.world.node_tree.nodes['Background'].inputs[1].default_value=.62
C.scene.render.filepath='/home/claude/proto/mz/N3_f.png'; bpy.ops.render.render(write_still=True); print('ok')
