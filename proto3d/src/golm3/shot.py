"""確認用の画像：python shot.py out.png view [w] [spp] ; view=front|side|back|q|head...|all"""
import sys
import os
if os.environ.get("PART"):from lib import *
else:from model import *
import time
def studio():
    s=C.scene;s.render.engine='CYCLES';s.cycles.use_denoising=True;s.cycles.device='CPU';s.cycles.max_bounces=4;s.view_settings.view_transform='Standard'
    w=D.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.80,.84,.88,1);w.node_tree.nodes['Background'].inputs[1].default_value=.75
    for r,e in(((50,0,30),2.6),((60,0,-60),.9),((70,0,170),1.0)):
        l=D.lights.new('l','SUN');l.energy=e;l.angle=.15;o=D.objects.new('l',l);o.rotation_euler=[math.radians(q) for q in r];s.collection.objects.link(o)
    PR={'navy':(.45,.15),'navy2':(.5,.15),'gray':(.46,.3),'gray2':(.5,.3),'gold':(.5,.1),'gun':(.42,.6),'rifle':(.48,.45),'rifle2':(.55,.35),'steel':(.28,.9),'axe':(.42,.7),'dark':(.8,0),'white':(.6,0),'glass':(.15,0),'inner':(.5,.4),'yel':(.5,.15),'yel2':(.5,.15),'met':(.42,.7),'met2':(.5,.5),'pipe':(.4,.75),'red':(.7,0),'redp':(.5,.2),'lampo':(.3,0),'lampw':(.3,0),'lensb':(.1,0),'rub':(.7,0)}
    for m in D.materials:
        m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*COL[m.name],1)
        if m.name=='glow':b.inputs['Emission Color'].default_value=(1,.42,.14,1);b.inputs['Emission Strength'].default_value=4
        elif m.name in PR:b.inputs['Roughness'].default_value,b.inputs['Metallic'].default_value=PR[m.name]
VW={'can':((.8,-1,.25),(1.0,0,6.2),4.4),'canb':((.9,1,.3),(1.0,.4,6.0),4.2),'cans':((1,0,0),(1.0,0,6.0),4.6),'arA':((-.6,-1,.1),(-1.3,-.2,4.2),3.4),'arB':((-1,0,.05),(-1.3,-.2,4.2),3.4),'arC':((-.4,1,.1),(-1.3,-.2,4.2),3.4),'cmpf':((0,-1,0),(0,0,3.3),7.2),'cmpb':((0,1,0),(0,0,3.3),7.2),'cmpr':((-1,0,0),(0,0,3.3),7.2),'cmpq':((-.6,-1,.08),(0,0,3.3),7.2),'c1':((.35,-1,.08),(0,-.1,4.9),2.5),'c2':((-.5,-1,.1),(-1.1,-.2,3.6),2.6),'c3':((.6,-1,.15),(1.2,-.5,3.9),2.2),'c4':((-1,.35,.1),(-1.1,-.1,3.7),2.6),'c5':((-.4,1,.15),(0,.2,4.5),2.9),'c6':((-.45,-1,.12),(-.7,0,1.3),3.4),'c7':((.5,1,.15),(.7,0,1.3),3.4),'c8':((.8,1,.2),(9.1,0,3.6),2.2),'kneeA':((.6,-1,.1),(-.7,-.1,2.0),1.6),'kneeB':((-.7,-1,.1),(-.7,-.1,2.0),1.6),'kneeC':((0,-1,.02),(-.7,-.1,2.0),1.6),'kneeD':((.7,1,.1),(-.7,-.1,2.0),1.6),'stripe':((-1,-.25,.1),(-1.1,-.2,1.2),2.2),'lF':((0,-1,0),(-.72,0,1.65),3.5),'lS':((1,0,0),(.8,0,1.65),3.5),'lB':((0,1,0),(-.72,0,1.65),3.5),'lQ':((-.75,-1,.1),(-.8,0,1.65),3.5),'hangS':((1,0,.05),(9.2,0,3.9),2.4),'hangF':((0,-1,.05),(9.2,0,3.9),2.4),'hangB':((.2,1,.05),(9.2,0,3.9),2.4),'eL':((1,0,.08),(1.25,-.2,4.0),1.7),'eLf':((.5,-1,.2),(1.25,-.2,4.0),1.7),'eLb':((.8,1,.1),(1.25,-.1,4.0),1.7),'eR':((-1,0,.05),(-1.15,-.1,3.8),1.9),'eRf':((-.15,-1,.05),(-1.15,-.1,3.8),1.9),'eRb':((-.3,1,.05),(-1.15,-.1,3.8),1.9),'cmpb':((0,1,0),(0,0,3.3),7.2),'cmpf':((0,-1,0),(0,0,3.3),7.2),'cmps':((1,0,0),(0,0,3.3),7.2),'cmpq':((-.55,-1,.03),(0,0,3.3),7.2),'cmpqb':((.75,1,.25),(0,0,3.3),7.2),'axe':((.2,-1,.05),(1.6,-.9,5.7),2.1),'fist':((-.2,-1,.15),(1.45,-.6,3.8),1.3),'fisto':((1,-.4,.2),(1.45,-.6,3.8),1.3),'armr':((-.7,-1,.05),(-1.25,-.1,3.7),2.0),'gunv':((-1,-.35,.05),(-1.3,-.5,2.6),2.8),'gunf':((-.2,-1,.05),(-1.3,-.5,2.6),2.8),'gunb':((1,-.8,.1),(-1.3,-.5,2.6),2.8),'pack':((.5,1,.2),(.1,.4,4.8),2.6),'hip':((-.5,-1,.0),(0,0,3.45),2.0),'shin':((-.5,-1,.1),(-.9,-.2,1.2),2.8),'legb':((-.6,1,.1),(-.6,0,1.4),3.2),'wf':((-.35,-1,.05),(0,-.3,3.5),1.6),'wt':((-.45,-1,.75),(0,-.3,3.5),1.6),'ws':((-1,-.35,.25),(-.5,-.2,3.55),1.3),'wu':((-.6,-1,-.6),(-.2,-.2,3.4),1.5),'hin':((1,.35,.0),(-1.2,-.2,2.95),1.1),'hbk':((-.3,1,.1),(-1.2,-.2,2.95),1.2),'hl':((.1,1,.1),(1.2,-.1,3.1),1.5),'under':((-.3,-.6,-1),(0,0,2.6),6),'front':((0,-1,.0),(0,0,3.05),6.5),'side':((-1,0,0),(0,0,3.05),6.5),'back':((0,1,0),(0,0,3.05),6.5),'q':((.62,-1,.08),(0,0,3.05),6.5),'qb':((-.8,1,.25),(0,0,3.05),6.5),'left':((1,0,0),(0,0,3.05),6.5),'low':((-.7,-1,-.25),(0,0,3.05),6.5),'top':((-.5,-.6,1),(0,0,3.3),6.5),
'h1':((0,-1,0),(0,-.1,5.52),1.35),'h2':((1,0,0),(0,-.3,5.52),1.35),'h3':((0,1,0),(0,0,5.52),1.35),'h4':((-.62,-1,.12),(0,-.2,5.52),1.35),'headf':((0,-1,0),(0,-.1,5.5),1.5),'heads':((-1,0,0),(0,.15,5.5),1.7),'headq':((.62,-1,.1),(0,-.1,5.5),1.6),'chest':((.25,-1,.05),(0,0,4.4),2.9),'bust':((.62,-1,.08),(.2,0,4.6),3.3),'legs':((-.5,-1,.1),(0,0,1.3),3.0),'handr':((-.4,-1,.0),(-1.2,-.2,3.2),1.6),'handr2':((-1,-.1,.0),(-1.2,-.2,3.2),1.6),'backc':((-.35,1,.2),(0,.2,4.4),3.0),'shf':((.89,-.45,0),(1.4,-.4,3.2),3.3),'shb':((-.6,1,.1),(1.3,-.2,3.4),2.6),'foot':((-1,-.8,.3),(-.9,0,.7),1.9)}
def shot(out,view,w=600,spp=12):
    d,t,sc=VW[view];d=V(d).normalized();t=V(t);cam=D.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=sc;o=D.objects.new('c',cam);C.scene.collection.objects.link(o);o.location=t+d*20;o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();s=C.scene;s.camera=o;s.render.resolution_x=int(w*(.66 if sc in(6.5,7.2) else 1));s.render.resolution_y=w;s.cycles.samples=spp;s.render.filepath=out;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    t=time.time();build();print('parts',len(PARTS),'tris',sum(len(p.vertices)-2 for o in PARTS for p in o.data.polygons),time.time()-t);studio()
    from PIL import Image
    ims=[]
    W=int(sys.argv[3]) if len(sys.argv)>3 else 700;S=int(sys.argv[4]) if len(sys.argv)>4 else 10
    for v in sys.argv[2].split(','):shot('/tmp/_s.png',v,W,S);ims.append(Image.open('/tmp/_s.png').convert('RGB'))
    im=Image.new('RGB',(sum(i.width for i in ims),W));x=0
    for i in ims:im.paste(i,(x,0));x+=i.width
    im.save(sys.argv[1]);print('done',time.time()-t)
