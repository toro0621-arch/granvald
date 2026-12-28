"""部位だけの点検：資料と同じ向きで並べる"""
import sys,os;name,out=sys.argv[1:3];sys.argv=['x'];os.environ['PART']='1'
from shot import *
from PIL import Image
def cam(d,t,sc,w,h,f=None):
    f=f or f'/tmp/_p{os.getpid()}.png'
    d=V(d).normalized();q=D.cameras.new('c');q.type='ORTHO';q.ortho_scale=sc*max(w,h)/h;o=D.objects.new('c',q);C.scene.collection.objects.link(o);o.location=V(t)+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s=C.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=8;s.render.filepath=f;bpy.ops.render.render(write_still=True);return Image.open(f).convert('RGB')
def go(sheet,L,y0,y1,w,cz,sc,H=950):
    studio();R=Image.open('ref/'+sheet+'.jpg').convert('RGB');k=H/(y1-y0);W=int(w*k);o=Image.new('RGB',(W*2*len(L),H))
    for i,(d,cx,t) in enumerate(L):o.paste(R.crop((cx-w//2,y0,cx-w//2+w,y1)).resize((W,H),3),(2*i*W,0));o.paste(cam(d,V(t)+V((0,0,cz)),sc,W,H),(2*i*W+W,0))
    o.save(out);print(o.size)
def sq(L,n=3,s=800,hide=None):
    studio();o=Image.new('RGB',(s*n,s*((len(L)+n-1)//n)))
    for i,(d,t,sc) in enumerate(L):o.paste(cam(d,t,sc,s,s),(i%n*s,i//n*s))
    o.save(out)
z=lambda y:(G0Y-y)*FS
FR,RT_,BA,LT=(0,-1,0),(-1,0,0),(0,1,0),(1,0,0)
if name=='head':
    import head as A;A.build();go('head2',[(FR,186,(0,0,0)),(RT_,508,(0,-(532-520)*FS,0)),(BA,832,(0,0,0))],135,495,330,z(A.HT+(315-141)*A.K),360*A.K*FS)
if name=='body':
    import body as A;A.build();go('body',[(FR,217,(0,0,0)),(RT_,520,(0,0,0)),(BA,853,(0,0,0))],192,592,230,z(392),400*FS)
if name=='leg':
    import legs as A;A.local();go('leg',[(FR,214,(0,0,0)),(RT_,530,(0,-33*A.S,0)),(BA,852,(0,0,0))],180,712,300,(702-446)*A.S,532*A.S)
if name=='legq':
    import legs as A;A.build();sq([((-.7,-1,.15),(-.85,0,1.2),2.9),((-.8,.9,.15),(-.85,0,1.2),2.9),((0,-1,.1),(0,0,1.4),3.4)])
if name in('full','aim'):
    from model import *
    build('rest' if name=='full' else 'aim')
    if name=='full':go('full',[(FR,217,(0,0,0)),(RT_,560,(0,-40*FS,0)),(BA,853,(0,0,0)),(LT,1160,(0,-34*FS,0))],25,712,380,z(368),687*FS)
    else:sq([((-.6,-1,.1),(-.1,-.5,3.0),6.8),((1,-.45,.1),(0,-.6,3.0),6.8),((-1,.0,.05),(-.3,-1.0,3.6),4.4),((-.55,-.9,.45),(-.7,-1.0,4.2),2.4),((1,-.1,.1),(-.6,-1.0,4.2),1.9),((.6,-.8,-.4),(-.4,-1.8,4.2),2.2)])
if name=='det':
    from model import *
    build('rest');sq([((-.6,-1,.1),(-1.2,-.4,4.3),2.6),((-1,.1,.1),(-1.2,-.4,4.3),2.6),((-.3,1,.15),(-1.0,0,4.3),2.6),((.3,-1,.1),(-1.4,-1.1,3.8),1.2),((-.9,.2,.1),(1.2,-.2,3.4),2.6),((.9,-.6,.1),(1.2,-.2,3.6),3.2)])
if name=='grip':
    from model import *
    build(None);A=WP.GP
    for p in PARTS:p.hide_render=p['bone'] not in('gun','hand_R2','hand_L2')
    r=A(930,140);l=A(655,120);sq([((1,-.1,.15),r,1.35),((-1,.2,.1),r,1.35),((.35,.6,1),r,1.35),((.2,-.4,-1),r,1.35),((1,-.2,.1),l,1.2),((-1,-.2,.1),l,1.2),((.1,-1,.4),l,1.2),((1,0,.05),A(670,140),4.3),((-1,0,.05),A(670,140),4.3)])
if name=='cl':
    from model import *
    build('rest');sq([((.25,1,.15),(-.4,.8,5.0),2.4),((-1,.6,.2),(-.5,.8,4.6),2.6),((1,.7,.2),(-.3,.8,4.6),2.6),((-.5,-1,.1),(1.2,-.3,2.9),2.0),((.1,1,.1),(1.2,0,3.4),2.6),((-1,-.3,.15),(-1.2,-.2,4.2),2.8)])

if name=='bk':
    from model import *
    build('rest');sq([((0,1,.05),(-.1,.8,4.7),3.2),((-1,.6,.2),(-.3,.8,4.6),2.4),((1,.7,.2),(-.3,.8,4.6),2.4),((0,.35,1),(-.2,.8,4.6),2.6),((0,-1,0),(0,-.5,5.52),1.0),((1,-.8,.1),(0,-.5,5.52),1.0),((1,0,.05),(0,-.5,5.52),1.0),((.3,-1,.6),(0,-.5,5.52),1.0),((.3,-1,-.5),(0,-.5,5.52),1.0)])

if name=='eye':
    import head as A;A.build();H_=A.H;sq([((0,-1,0),H_(0,640,345),.62),((-.75,-1,.05),H_(-20,620,345),.66),((-1,0,0),H_(-100,560,340),.62),((-1,.12,.25),H_(-100,540,300),.62),((-.8,.8,.05),H_(-90,440,325),.5),((-.35,-1,-.25),H_(-20,640,370),.62)])
