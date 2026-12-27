"""部位だけの点検：pv.py body|leg|arm|lance|shield 出力 … 資料と同じ向きで並べる"""
import sys,os;name,out=sys.argv[1:3];sys.argv=['x'];os.environ['PART']='1'
from shot import *
import shot;from PIL import Image
def cam(d,t,sc,w,h,f='/tmp/_p.png'):
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=sc*max(w,h)/h;o=D.objects.new('c',q);C.scene.collection.objects.link(o);o.location=V(t)+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s=C.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=8;s.render.filepath=f;bpy.ops.render.render(write_still=True);return Image.open(f).convert('RGB')
def go(sheet,L,y0,y1,w,cz,sc,H=950):
    """L=[(向き,図の中心x,寸法の中心)] y0,y1=資料の範囲 cz=その中心の高さ sc=高さの寸法"""
    studio();R=Image.open('ref/'+sheet+'.jpg').convert('RGB');k=H/(y1-y0);W=int(w*k);o=Image.new('RGB',(W*2*len(L),H))
    for i,(d,cx,t) in enumerate(L):
        o.paste(R.crop((cx-w//2,y0,cx-w//2+w,y1)).resize((W,H),3),(2*i*W,0));o.paste(cam(d,V(t)+V((0,0,cz)),sc,W,H),(2*i*W+W,0))
    o.save(out);print(o.size)
if name=='body':
    import body as B;B.chest();B.pack();B.skirts();y0,y1=95,620;cz=B.ZW-(((y0+y1)/2-95)*2.857-B.YW)*B.S;go('body',[((0,-1,0),207,(0,0,0)),((-1,0,0),535,(0,-.0,0)),((0,1,0),858,(0,0,0)),((1,0,0),1182,(0,0,0))],y0,y1,330,cz,(y1-y0)*2.857*B.S)
if name=='bodyq':
    import body as B;B.build();studio();o=Image.new('RGB',(2400,800))
    for i,(d,t,sc) in enumerate((((.62,-1,.25),(0,0,4.5),3.4),((-.7,1,.25),(0,.2,4.4),3.4),((.3,-1,.05),(0,-.2,5.4),1.8))):o.paste(cam(d,t,sc,800,800),(i*800,0))
    o.save(out)
if name=='leg':
    import legs as L;L.local();y0,y1=80,710;go('leg',[((0,-1,0),212,(0,0,0)),((-1,0,0),530,(0,0,0)),((0,1,0),850,(0,0,0)),((-.6,-1,.2),1150,(0,0,0))],y0,y1,300,(L.SOLE-650)*L.S,(y1-y0)*2.06*L.S)
if name=='arm':
    import arms as A;A.local();y0,y1=80,480;go('arm',[((0,-1,0),205,(-A.SX-.40,0,A.SH.z)),((-1,0,0),530,(-A.SX-.4,0,A.SH.z)),((0,1,0),855,(-A.SX-.40,0,A.SH.z)),((1,0,0),1155,(-A.SX-.4,0,A.SH.z))],y0,y1,170,(A.Y0-620)*A.SA,400*3.1*A.SA)

if name=='close':
    from model import *
    build();studio();o=Image.new('RGB',(2400,1600))
    for i,(d,t,sc) in enumerate((((-.6,-1,.1),(-1.25,-.2,3.0),1.3),((-1,.2,.1),(-1.25,-.1,3.0),1.3),((.4,-1,.2),(-1.35,-1.6,1.3),2.0),((1,-.4,.1),(1.5,-.2,3.5),2.6),((-.85,.75,.1),(1.4,0,3.5),2.4),((.3,-1,.05),(1.2,-.2,3.0),1.4))):o.paste(cam(d,t,sc,800,800),(i%3*800,i//3*800))
    o.save(out)

if name=='hand':
    from model import *
    build();studio();o=Image.new('RGB',(3200,800))
    for i,(d,t,sc) in enumerate((((1,-.3,.1),(-1.2,-.05,3.0),.9),((.5,-1,-.1),(-1.2,-.1,3.0),.9),((.0,-1,.3),(-1.4,-1.5,1.6),1.5),((.6,.3,0),(1.35,0,3.0),1.0))):
        if i==0:h=[p for p in PARTS if p['bone'] in('hand_R','sword','fore_R')];[setattr(p,'hide_render',p not in h) for p in PARTS]
        if i==3:[setattr(p,'hide_render',p['bone'] not in('hand_L','shield','fore_L')) for p in PARTS]
        o.paste(cam(d,t,sc,800,800),(i*800,0))
    o.save(out)
