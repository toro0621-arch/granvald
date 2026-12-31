# 地面：草地・土の道（わだち）・小石・草の株。mzlay3.py から読む
def G_():
    mesh('ground',[(-900,-23,0),(900,-23,0),(900,1200,0),(-900,1200,0)],[(0,1,2,3)],GRASS)
    def strip(pt,w,z,n=700):
        vs=[];fs=[];cs=[]; U=[(-1.7,0),(-1.15,.55),(-.8,1),(-.42,.72),(0,.45),(.42,.72),(.8,1),(1.15,.55),(1.7,0)]; m=len(U)
        for a in range(n+1):
            x,y,nx,ny=pt(a/n); e=1+.45*noise.noise((x*.35,y*.35,3))+.2*noise.noise((x*1.3,y*1.3,8))
            for u,v in U: vs.append((x+nx*u*w*e,y+ny*u*w*e,z)); cs.append((max(0,min(1,v+.5*noise.noise((x*.8+u,y*.8,5)))) if 0<v else 0,0,0,1))
        for a in range(n): fs+=[(a*m+b,a*m+b+1,a*m+b+m+1,a*m+b+m) for b in range(m-1)]
        o=mesh('ground',vs,fs,GRASS); c=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); c.data.foreach_set('color',[q for k in cs for q in k])
    R1=lambda x:5.6+.7*math.sin((x+80)/160*23)+.4*math.sin((x+80)/160*51)
    strip(lambda t:(-90+180*t,R1(-90+180*t),0,1),1.9,.004); strip(lambda t:(-24+34*t,-21+62*t,.88,-.48),1.15,.008); strip(lambda t:(30-30*t,-21+90*t,.95,.31),1.05,.012)
    def onroad(x,y):
        if abs(y-R1(x))<2.0*(1+.5*noise.noise((x*.5,y*.5,4))): return True
        for x0,y0,dx,dy in((-24,-21,34,62),(30,-21,-30,90)):
            l=math.hypot(dx,dy); 
            if abs((x-x0)*dy-(y-y0)*dx)/l<1.25*(1+.5*noise.noise((x*.6,y*.6,6))): return True
        return False
    rr=random.Random(5)
    def tuft(sd,kind):      # 草の株：細い葉を根もとから広げる
        r=random.Random(sd); vs=[];fs=[]
        for b in range(26 if kind<2 else 40):
            a=r.uniform(0,6.283); L_=r.uniform(.10,.24)*(1.9 if kind==1 else 1 if kind==0 else .62); q=r.uniform(.15,.75); x0,y0=r.gauss(0,.13)*(2.2 if kind==2 else 1),r.gauss(0,.13)*(2.2 if kind==2 else 1); w=r.uniform(.009,.017); sx,sy=-math.sin(a)*w,math.cos(a)*w; k=len(vs)
            for f in(0,.5): z=L_*f; h=L_*q*f*f; vs+=[(x0+math.cos(a)*h-sx*(1-f*.5),y0+math.sin(a)*h-sy*(1-f*.5),z),(x0+math.cos(a)*h+sx*(1-f*.5),y0+math.sin(a)*h+sy*(1-f*.5),z)]
            vs.append((x0+math.cos(a)*L_*q,y0+math.sin(a)*L_*q,L_*(1-.3*q))); fs+=[(k,k+1,k+3,k+2),(k+2,k+3,k+4)]
        return vs,fs
    cnt=0
    BG=[nmat('g3%d'%i,c,c2,.35)[0] for i,(c,c2) in enumerate([((.060,.105,.022),(.200,.250,.070)),((.085,.120,.030),(.270,.265,.095)),((.045,.085,.020),(.140,.190,.050))])]
    for t in range(9):       # 遠くの草：大きめの株をまばらに、地平線の手前までつなぐ
        v,f=tuft(50+t,2); ch=mesh('tuft',[(a*2.6,b*2.6,c*1.9) for a,b,c in v],f,BG[t%3]); pts=[]
        for _ in range(9000): y=48+230*rr.random()**1.5; x=rr.uniform(-1,1)*(31*(y+26)/26+2); (noise.noise((x*.06,y*.06,1))<.25 or rr.random()<.3) and not onroad(x,y) and pts.append((x,y,0))
        me=D.meshes.new('p'); me.from_pydata(pts,[],[]); pa=D.objects.new('ptuft',me); C.scene.collection.objects.link(pa); pa.instance_type='VERTS'; ch.parent=pa
    for t in range(16):
        kind=[0,0,0,0,0,2,2,2,2,2,2,1,0,2,0,2][t]; ch=mesh('tuft',*tuft(t,kind),BG[(0,1,2,0,1)[t%5]]); pts=[]
        for _ in range(9000 if kind!=1 else 1500):
            y=-9+62*rr.random()**1.55; x=rr.uniform(-1,1)*(31*(y+26)/26+2)
            if onroad(x,y) and rr.random()<.95: continue
            if noise.noise((x*.22,y*.22,1))>(.22 if kind==2 else .02) and rr.random()<.85: continue
            pts.append((x,y,0))
        me=D.meshes.new('p'); me.from_pydata(pts,[],[]); pa=D.objects.new('ptuft',me); C.scene.collection.objects.link(pa); pa.instance_type='VERTS'; ch.parent=pa; cnt+=len(pts)
    STN=nmat('stone',(.09,.08,.07),(.24,.21,.175),5)[0]
    for t in range(6):      # 小石
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); o=C.object; h=rr.uniform(.035,.085)
        for v in o.data.vertices: q=v.co.copy(); s=1+.5*noise.noise(q*1.3+V((t*7,0,0))); v.co=V((q.x*s*h*1.3,q.y*s*h,q.z*s*h*.65))
        o.data.materials.clear(); o.data.materials.append(STN); pts=[]
        while len(pts)<300:
            y=-9+45*rr.random()**1.6; x=rr.uniform(-1,1)*(31*(y+26)/26+2)
            if onroad(x,y) or rr.random()<.12: pts.append((x,y,0))
        me=D.meshes.new('p'); me.from_pydata(pts,[],[]); pa=D.objects.new('pst',me); C.scene.collection.objects.link(pa); pa.instance_type='VERTS'; o.parent=pa
    print('草の株',cnt,flush=True)
on('g',G_)
