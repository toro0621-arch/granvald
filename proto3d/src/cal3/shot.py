"""確認用の画像：python shot.py out.png view [w] [spp] ; view=front|side|back|q|head...|all"""
import sys
from model import *
import time
def studio():
    s=C.scene;s.render.engine='CYCLES';s.cycles.use_denoising=True;s.cycles.device='CPU';s.cycles.max_bounces=4;s.view_settings.view_transform='Standard'
    w=D.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.80,.84,.88,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
    for r,e in(((50,0,30),2.6),((60,0,-60),.9),((70,0,170),1.0)):
        l=D.lights.new('l','SUN');l.energy=e;l.angle=.15;o=D.objects.new('l',l);o.rotation_euler=[math.radians(q) for q in r];s.collection.objects.link(o)
    PR={'mount':(.50,.45),'navy':(.42,.30),'navy2':(.5,.3),'gold':(.36,.85),'gun':(.45,.6),'rifle':(.5,.4),'rifle2':(.55,.3),'steel':(.25,.95),'steel2':(.35,.9),'white':(.6,0),'olive':(.55,.1),'brown':(.6,0),'dark':(.7,0),'inner':(.5,.4)}
    for m in D.materials:
        m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*COL[m.name],1)
        if m.name=='glow':b.inputs['Emission Color'].default_value=(1,.62,.16,1);b.inputs['Emission Strength'].default_value=2.5
        elif m.name in PR:b.inputs['Roughness'].default_value,b.inputs['Metallic'].default_value=PR[m.name]
VW={"e1":((-.7,-1,.1),(-.9,0,4.2),1.2),"e2":((-1,.1,-.5),(-.9,0,4.3),1.2),"e3":((.5,-1,.0),(-.9,0,4.2),1.2),"e4":((-.6,1,.1),(-.9,0,4.2),1.2),"e5":((-1,0,0),(-.9,0,4.2),1.2),"e6":((-.8,-1,.9),(-.9,0,4.2),1.2),"mr1":((-.75,1,.35),(-.62,.45,4.7),1.5),"mr2":((-1,-.05,.1),(-.62,.45,4.7),1.5),"mr3":((.1,1,.1),(-.55,.45,4.7),1.5),"mg1":((.7,1,.45),(-.15,.5,3.6),1.4),"mg2":((-.35,1,.9),(-.2,.5,3.6),1.4),"mg3":((0,.0,1),(-.15,.5,3.6),1.4),"sf":((.891,-.454,0),(1.5,-.45,3.4),3.9),"sbk":((-.891,.454,0),(1.4,-.45,3.4),3.9),"sq":((-.6,.9,.25),(1.4,-.45,3.5),3.6),"sw":((-.891,.454,0.0),(1.4,-.45,4.4),1.9),"lb1":((.9,.9,.25),(0,0,0),1),"lb2":((-.7,1,.5),(0,0,0),1),"lb3":((1,-.1,.1),(0,0,0),1),"mp":((-.9,-1.1,.62),(0,0,2.6),7.2),'hq1':((-.7,-1,.1),(-1.15,-.15,2.9),1.2),'hq2':((-1,.1,.1),(-1.15,-.15,2.9),1.2),'hq3':((.6,-1,0),(1.1,-.15,2.9),1.2),'sb4':((-.89,.45,.12),(1.3,-.35,3.6),3.6),'sb5':((-1,-.45,.1),(1.25,-.4,3.6),3.6),'ak1':((-.15,-1,.05),(-.95,-.1,.62),1.25),'ak2':((-1,-.1,.05),(-.95,-.1,.62),1.25),'ak3':((.8,-1,.1),(-.95,-.1,.62),1.25),'ak4':((-.7,-1,.5),(-.95,-.1,.62),1.25),'ak5':((-.4,1,.1),(-.95,-.1,.62),1.25),'sb1':((-.89,.45,.05),(1.3,-.35,3.3),3.4),'sb2':((-.3,1,.25),(1.2,-.2,3.4),3.2),'sb3':((-1,-.35,.1),(1.2,-.4,3.6),3.6),'wa':((-.25,1,.15),(0,.4,3.7),3.2),'el1':((-.35,-1,.05),(-.95,0,4.05),1.0),'el2':((-1,-.1,.05),(-.95,0,4.05),1.0),'el3':((-.4,1,.1),(-.95,0,4.05),1.0),'kn1':((-.15,-1,.0),(-.66,-.4,2.0),1.3),'sw1':((.7,1,.1),(.75,.4,3.6),1.4),'sw2':((1,-.2,.1),(.75,.4,3.6),1.4),'sw3':((.3,-1,.2),(.75,.4,3.6),1.4),'wf':((-.35,-1,.05),(0,-.3,3.5),1.6),'wt':((-.45,-1,.75),(0,-.3,3.5),1.6),'ws':((-1,-.35,.25),(-.5,-.2,3.55),1.3),'wu':((-.6,-1,-.6),(-.2,-.2,3.4),1.5),'hin':((1,.35,.0),(-1.2,-.2,2.95),1.1),'hbk':((-.3,1,.1),(-1.2,-.2,2.95),1.2),'hl':((.1,1,.1),(1.2,-.1,3.1),1.5),'under':((-.3,-.6,-1),(0,0,2.6),6),'front':((0,-1,.0),(0,0,3.05),6.5),'side':((-1,0,0),(0,0,3.05),6.5),'back':((0,1,0),(0,0,3.05),6.5),'q':((.62,-1,.08),(0,0,3.05),6.5),'qb':((-.8,1,.25),(0,0,3.05),6.5),'left':((1,0,0),(0,0,3.05),6.5),'low':((-.7,-1,-.25),(0,0,3.05),6.5),'top':((-.5,-.6,1),(0,0,3.3),6.5),
'headf':((0,-1,0),(0,-.1,5.5),1.5),'heads':((-1,0,0),(0,.15,5.5),1.7),'headq':((.62,-1,.1),(0,-.1,5.5),1.6),'chest':((.25,-1,.05),(0,0,4.4),2.9),'bust':((.62,-1,.08),(.2,0,4.6),3.3),'legs':((-.5,-1,.1),(0,0,1.3),3.0),'handr':((-.4,-1,.0),(-1.2,-.2,3.2),1.6),'handr2':((-1,-.1,.0),(-1.2,-.2,3.2),1.6),'backc':((-.35,1,.2),(0,.2,4.4),3.0),'shf':((.89,-.45,0),(1.4,-.4,3.2),3.3),'shb':((-.6,1,.1),(1.3,-.2,3.4),2.6),'lq':((-.62,-1,.12),(-.95,-.1,1.05),2.4),'lb':((-.5,1,.15),(-.95,-.1,1.05),2.4),'foot':((-1,-.8,.3),(-.9,0,.7),1.9)}
HID=[]
def shot(out,view,w=600,spp=12):
    d,t,sc=VW[view];d=V(d).normalized();t=V(t);cam=D.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=sc;o=D.objects.new('c',cam);C.scene.collection.objects.link(o);o.location=t+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s=C.scene;s.camera=o;s.render.resolution_x=int(w*(.62 if sc==6.5 else 1));s.render.resolution_y=w;s.cycles.samples=spp;s.render.filepath=out;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    t=time.time();build()
    for o in PARTS:
        if o['bone'] in('hgun','hsword'):o.hide_render=True
    print('parts',len(PARTS),'tris',sum(len(p.vertices)-2 for o in PARTS for p in o.data.polygons),time.time()-t);studio()
    from PIL import Image
    ims=[]
    W=int(sys.argv[3]) if len(sys.argv)>3 else 700;S=int(sys.argv[4]) if len(sys.argv)>4 else 10
    for v in sys.argv[2].split(','):shot('/tmp/_s.png',v,W,S);ims.append(Image.open('/tmp/_s.png').convert('RGB'))
    im=Image.new('RGB',(sum(i.width for i in ims),W));x=0
    for i in ims:im.paste(i,(x,0));x+=i.width
    im.save(sys.argv[1]);print('done',time.time()-t)
