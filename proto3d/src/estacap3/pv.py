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
r2=math.sqrt(.5)
V8=[(0,-1,0),(-r2,-r2,0),(-1,0,0),(-r2,r2,0),(0,1,0),(r2,r2,0),(1,0,0),(r2,-r2,0)]
def go8(sheet,cx,y0,y1,w,cz,sc,off,sel,H=900):
    '''資料と同じ向きの絵を、上下に並べる'''
    studio();R=Image.open('ref/'+sheet+'.jpg').convert('RGB');k=H/(y1-y0);W=int(w*k);o=Image.new('RGB',(W*len(sel),H*2))
    for j,i in enumerate(sel):
        d=V(V8[i]);s=V((0,0,1)).cross(d);t=V((0,0,cz))-s*(off[i]*sc/(y1-y0));o.paste(R.crop((cx[i]-w//2,y0,cx[i]-w//2+w,y1)).resize((W,H),3),(j*W,0));o.paste(cam(V8[i],t,sc,W,H),(j*W,H))
    o.save(out);print(o.size)
SEL=list(map(int,os.environ.get('SEL','0,1,2,3,4').split(',')))
if name=='leg':
    import legs as A;A.local();go8('leg',[118,276,434,592,751,909,1070,1225],195,665,150,(656-430)*A.S,470*A.S,[0,-12,-18,-12,0,12,18,12],SEL)
if name=='body':
    import body as A;A.build();go8('body',[120,280,436,595,752,910,1067,1227],195,545,170,A.z_(370),350*A.kb,[0]*8,SEL)
if name=='head':
    import head as A;A.build();go8('head',[118,277,435,593,750,909,1067,1225],295,445,160,A.H(0,435,370).z,150*A.kh,[0]*8,SEL)
if name=='arm':
    import arms as A;A.local();go8('arm',[120,276,435,594,752,909,1067,1225],145,675,150,(378-410)*A.ka,530*A.ka,[0]*8,SEL)
if name in('full','aim','draw'):
    from model import *
    build({'full':'rest'}.get(name,name))
    if name=='full':go8('full',[145,315,455,597,767,936,1073,1213],175,650,190,z(412.5),475*FS,[0]*8,SEL)
    else:sq([((-.6,-1,.1),(-.1,-.5,3.4),7.6),((1,-.45,.1),(0,-.6,3.4),7.6),((0,-1,.05),(0,-.6,3.4),7.6),((-1,0,.05),(0,-.8,4.4),4.4),((-.55,-.9,.45),(-.5,-1.0,4.6),2.8),((.6,-.8,.3),(-.2,-1.4,4.6),3.2)])
