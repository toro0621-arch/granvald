"""戦闘の背景（作り直し）：1枚の層には、同じ距離の物だけを置く。地面は平らな草と道だけ（立っている物は入れない）。
python mzlay2.py サンプル [層,...] → mz/N_<層>.png。カメラは機体の面（26）から、高さ2.6。"""
import sys; sm=sys.argv[1]; only=sys.argv[2].split(',') if len(sys.argv)>2 else None
src=open('/home/claude/proto/mzlay.py').read(); sys.argv=['x',sm]
exec(src[:src.index("MAP=['MMMMM")])
S=6.2; R2=math.sqrt(.5); K=S*R2; Z=random.Random(2024); ty={}; ch={}; NX,NY=24,28; LAMPS=[]; hs={}
i=src.index("# 草地の材質に、道と石畳を足す"); exec(src[i:src.index("IDS=[]      #")]); 
def rec(*a): pass
i=src.index("def rock(x,y,z,s):"); exec(src[i:src.index("def track(f,*a)")])
wpos=lambda i,j:(i,j)
exec(open('/home/claude/proto/builds.py').read().split("def at(x,y)")[0])
DZ=dict(a=36,b=48,c=68,d=100,e=155,f=760); LY={k:[] for k in DZ}; LY['g']=[]
cam.data.type='PERSP'; cam.location=(0,-26,2.6); cam.data.lens=36*26/62; cam.rotation_euler=(math.pi/2,0,0); cam.data.shift_y=(6.6-2.6)/62; cam.data.clip_start=.5; cam.data.clip_end=6000; C.scene.cycles.max_bounces=4
def on(k,f): b=set(D.objects.keys()); f(); LY[k]+=[n for n in D.objects.keys() if n not in b]
W_=lambda k:62*DZ[k]/26/2      # 左右のはし
def P(p,k,x,ang=0,sc=1.2,dz=0): on(k,lambda:p.put(x,DZ[k]-26+dz,0,ang,sc))
def tr(f,k,x,s,dz=0): on(k,lambda:f(x,DZ[k]-26+dz,-.06,s))
def clump(k,x0,x1,n,s0,s1,con=.45,sh=2):
    for q in range(n): x=x0+(x1-x0)*(q+Z.uniform(.15,.85))/n; tr(conifer if Z.random()<con else broad,k,x,Z.uniform(s0,s1),Z.uniform(-.6,.6)*DZ[k]/48)
    for q in range(sh): tr(shrub,k,Z.uniform(x0,x1),Z.uniform(.8,1.3))
H1=[house(3.5,2.4,1.6,1.6,seed=61),house(3.3,2.4,1.8,1.7,'gray',seed=62),house(3.6,2.5,1.9,1.7,front='gable',seed=63),house(3.4,2.3,1.6,1.5,seed=64),house(4.2,2.5,1.7,1.7,'gray',seed=65)]
# a：すぐ後ろ。低い物だけまばらに
for x,l,a in((-33,5,0),(-28,5,0),(9,5,0),(14,5,0),(31,5,0)): P(fence(l),'a',x,a,1.0)
P(barrels(),'a',-17,0,1.1); P(cart(),'a',20.5,10,1.2); P(H1[1],'a',-9,8,1.35); tr(broad,'a',36,.62); tr(conifer,'a',2.5,.55); [tr(shrub,'a',x,Z.uniform(.8,1.2)) for x in(-39,-22,-3,5,17,26,39)]
# b：家並み
for x,h,a in((-46,0,6),(-37,2,0),(-15,3,-8),(16,0,4),(24.5,1,0),(47,4,-5)): P(H1[h],'b',x,a,1.35)
P(well(),'b',-29,0,1.3); clump('b',-26,-20,3,.55,.75); clump('b',-6,8,5,.55,.8); clump('b',31,42,5,.6,.85); [P(fence(5),'b',x,0,1.1) for x in(-42,-10.5,20.3)]; clump('b',-55,-50,2,.6,.8)
# c：林と家
clump('c',-78,-54,9,.75,1.05); clump('c',-34,-12,8,.75,1.05); clump('c',14,34,8,.75,1.05); clump('c',56,78,8,.75,1.05)
for x,h,a in((-47,1,0),(-40,3,5),(-4,2,-4),(6,0,0),(42,4,0),(50,2,6)): P(H1[h],'c',x,a,1.35)
# d・e：林の帯
clump('d',-116,-62,17,1.0,1.4); clump('d',-48,22,21,1.0,1.4); clump('d',38,116,23,1.0,1.4)
clump('e',-182,182,74,1.25,1.8,.6,0); clump('e',-182,182,60,.9,1.4,.7,0)
# f：遠い山なみ
def mts():
    for q in range(46): x=-930+q*41+Z.uniform(-14,14); n=noise.noise((x*.0045,2.2,1)); crag(x,DZ['f']-26+Z.uniform(-90,120),-14,Z.uniform(48,78),(115+130*max(0,n+.35))*Z.uniform(.7,1.15))
on('f',mts)
FC=CRAG.copy(); FC.name='farcrag'
for q in FC.node_tree.nodes:
    if q.type=='TEX_NOISE': q.inputs['Scale'].default_value*=.055; q.inputs['Detail'].default_value=5
    if q.type=='BUMP': q.inputs['Distance'].default_value*=16; q.inputs['Strength'].default_value=.6
for n in LY['f']:
    for sl in D.objects[n].material_slots: sl.link='OBJECT'; sl.material=FC
# 足もとの影だけを受ける板（層ごと）
for k in 'abcd':
    y=DZ[k]-26; w=W_(k)+4; o=mesh('catch',[(-w,y-2.2,.0),(w,y-2.2,.0),(w,y+7,.0),(-w,y+7,.0)],[(0,1,2,3)],GRASS); o.is_shadow_catcher=True; LY[k].append(o.name)
# 地面
def road2():      # 草地＋東西の土の道（機体の少し奥）＋ななめに横切る道
    mesh('ground',[(-900,-23,0),(900,-23,0),(900,1200,0),(-900,1200,0)],[(0,1,2,3)],GRASS)
    def strip(pt,w,z,cob=0,n=500):
        vs=[];fs=[];cs=[]
        for a in range(n+1):
            x,y,nx,ny=pt(a/n); e=1+.35*noise.noise((x*.35,y*.35,3)); 
            for u,v in((-1.5,0),(-.95,.9),(0,1),(.95,.9),(1.5,0)): vs.append((x+nx*u*w*e,y+ny*u*w*e,z)); cs.append((v,cob*v,0,1))
        for a in range(n): fs+=[(a*5+b,a*5+b+1,a*5+b+6,a*5+b+5) for b in range(4)]
        o=mesh('ground',vs,fs,GRASS); c=o.data.color_attributes.new('c','FLOAT_COLOR','POINT'); c.data.foreach_set('color',[q for k in cs for q in k])
    strip(lambda t:(-80+160*t,5.6+.7*math.sin(t*23)+.4*math.sin(t*51),0,1),1.15,.004)
    strip(lambda t:(-24+34*t,-21+62*t,.88,-.48),.75,.008); strip(lambda t:(30-30*t,-21+90*t,.95,.31),.7,.012)
on('g',road2)
def blades():
    for bi,n in((0,230000),(1,130000)):
        vs=[];fs=[]
        for _ in range(n):
            y=-21+70*Z.random()**1.7; x=Z.uniform(-1,1)*(31*(y+26)/26+2)
            if abs(y-5.6)<1.4 and Z.random()<.92: continue
            if noise.noise((x*.3,y*.3,1))>.1 and Z.random()<.75: continue
            L_=Z.uniform(.08,.19); a=Z.uniform(0,6.28); w=.04; dx,dy=math.cos(a)*w,math.sin(a)*w; k=len(vs); vs+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+Z.uniform(-.08,.08),y+Z.uniform(-.08,.08),L_)]; fs.append((k,k+1,k+2))
        mesh('blades',vs,fs,BL[bi])
on('g',blades)
MS={o.name for o in D.objects if o.type=='MESH'}
for k in(only or ['f','e','d','c','b','a','g']):
    keep=set(LY[k])
    for n in MS: D.objects[n].hide_render=n not in keep
    if k!='g' and k!='f': pass
    C.scene.render.filepath=f'/home/claude/proto/mz/N_{k}.png'; bpy.ops.render.render(write_still=True); print('層',k,len(keep),flush=True)
