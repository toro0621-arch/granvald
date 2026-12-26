"""確認用：python shot.py out.png view,view w spp"""
import sys,time
from model import *
def dec_nodes(N,L):
    """しま・印の (黄色, 白) を面の向きで選んで返す"""
    tc=N.new('ShaderNodeTexCoord').outputs['Object'];sp=N.new('ShaderNodeSeparateXYZ');L.new(tc,sp.inputs[0]);X,Y,Z=sp.outputs
    nn=N.new('ShaderNodeSeparateXYZ');L.new(N.new('ShaderNodeNewGeometry').outputs['True Normal'],nn.inputs[0])
    def mt(op,a,b):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:L.new(v,q.inputs[i])
        return q.outputs[0]
    px=mt('ADD',mt('DIVIDE',Y,S),950);py=mt('SUBTRACT',913,mt('DIVIDE',Z,S));xx=mt('DIVIDE',X,S);out=[]
    for f,u,v,cond in(('L',mt('DIVIDE',px,1920),mt('SUBTRACT',1,mt('DIVIDE',py,945)),mt('MULTIPLY',mt('GREATER_THAN',nn.outputs[0],.62),mt('GREATER_THAN',xx,0))),('R',mt('DIVIDE',px,1920),mt('SUBTRACT',1,mt('DIVIDE',py,945)),mt('MULTIPLY',mt('LESS_THAN',nn.outputs[0],-.62),mt('LESS_THAN',xx,0))),
      ('B',mt('SUBTRACT',.5,mt('DIVIDE',xx,640)),mt('SUBTRACT',1,mt('DIVIDE',mt('SUBTRACT',py,440),420)),mt('MULTIPLY',mt('GREATER_THAN',nn.outputs[1],.7),mt('GREATER_THAN',px,1700))),('F',mt('ADD',.5,mt('DIVIDE',xx,640)),mt('SUBTRACT',1,mt('DIVIDE',mt('SUBTRACT',py,440),420)),mt('MULTIPLY',mt('LESS_THAN',nn.outputs[1],-.75),mt('LESS_THAN',px,120)))):
        im=D.images.get('dec_'+f) or D.images.load(f'/home/claude/z/tk/dec_{f}.png');im.name='dec_'+f;im.colorspace_settings.name='Non-Color'
        t=N.new('ShaderNodeTexImage');t.image=im;t.extension='CLIP';c=N.new('ShaderNodeCombineXYZ');L.new(u,c.inputs[0]);L.new(v,c.inputs[1]);L.new(c.outputs[0],t.inputs[0]);s=N.new('ShaderNodeSeparateColor');L.new(t.outputs[0],s.inputs[0]);out.append((mt('MULTIPLY',s.outputs[0],cond),mt('MULTIPLY',s.outputs[1],cond)))
    a=[out[0][i] for i in(0,1)]
    for o in out[1:]:a=[mt('MAXIMUM',a[i],o[i]) for i in(0,1)]
    return a
PR={'body':(.48,.35),'bodyD':(.48,.35),'rearD':(.5,.3),'body2':(.55,.35),'iron':(.5,.55),'under':(.62,.4),'tire':(.85,0),'rim':(.55,.4),'hub':(.5,.6),'gun':(.42,.6),'oliv':(.55,.2),'wood':(.5,0),'pane':(.12,.3),'wire':(.5,.5),'orng':(.2,0),'whit':(.2,.1),'redl':(.25,0),'chrom':(.25,.9),'steel':(.35,.9),'hose':(.7,0),'brass':(.35,.9),'pipe':(.55,.5),'tank':(.45,.55),'dark':(.8,0),'lens':(.06,.2)}
COL['rearD']=COL['body2']
def studio():
    s=C.scene;s.render.engine='CYCLES';s.cycles.use_denoising=True;s.cycles.device='CPU';s.cycles.max_bounces=3;s.view_settings.view_transform='Standard'
    w=D.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.80,.82,.84,1);w.node_tree.nodes['Background'].inputs[1].default_value=.8
    for r,e in(((50,0,30),2.8),((60,0,-60),1.0),((70,0,170),1.2)):
        l=D.lights.new('l','SUN');l.energy=e;l.angle=.15;o=D.objects.new('l',l);o.rotation_euler=[math.radians(q) for q in r];s.collection.objects.link(o)
    for m in D.materials:
        if m.name not in PR:continue
        m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*COL[m.name],1);b.inputs['Roughness'].default_value,b.inputs['Metallic'].default_value=PR[m.name]
        if m.name in('bodyD','rearD'):
            a=dec_nodes(nt.nodes,nt.links);p=(*COL[m.name],1)
            for f,c in zip(a,(COL['ylw'],(.30,.31,.30))):
                q=nt.nodes.new('ShaderNodeMix');q.data_type='RGBA';nt.links.new(f,q.inputs['Factor'])
                if isinstance(p,tuple):q.inputs[6].default_value=p
                else:nt.links.new(p,q.inputs[6])
                q.inputs[7].default_value=(*c,1);p=q.outputs[2]
            nt.links.new(p,b.inputs['Base Color'])
mid=lambda x,y,X=0:P(x,y,X)
# (向き, 中心, 横幅, 縦/横)
VW={'a4':((.8,.8,.15),P(1850,260),420*S,1),'a1':((1,-.1,.75),P(1400,470),1000*S,.55),'a2':((-.6,1,.7),P(1450,470),900*S,.7),'a3':((.6,-.6,.6),P(1420,470),800*S,.7),'L':((1,0,0),P(960,472.5),1920*S,945/1920),'R':((-1,0,0),P(960,472.5),1920*S,945/1920),'F':((0,-1,0),P(0,465,0),810*S,945/810),'B':((0,1,0),P(0,465,0),810*S,945/810),'U':((0,0,-1),P(960,600,0),1920*S,.42),'T':((0,0,1),P(960,600,0),1920*S,.42),
'q':((.95,-1,.55),P(960,540),1750*S,.62),'qr':((-.9,1,.5),P(960,540),1750*S,.62),'ql':((-.9,-1,.45),P(960,540),1750*S,.62),'front':((.35,-1,.12),P(60,480),760*S,1),'gun':((.8,-1,.35),P(440,150),480*S,.7),'gunl':((1,0,0),P(440,150),480*S,.7),'gunb':((-.7,1,.4),P(440,150),480*S,.7),'gunf':((0,-1,.05),P(440,150),300*S,1),'cr':((1,-.5,.3),P(1400,300),1000*S,.6),'crb':((-.4,1,.3),P(1100,350),700*S,.9),'whl':((1,-.35,.12),P(580,780,300),760*S,.55),'low':((.6,-.7,-.6),P(960,600),1900*S,.6),'cab':((1,-.5,.15),P(300,470,200),700*S,.8),'rear':((.35,1,.15),P(1800,600),760*S,.8),'mid':((1,.2,.3),P(850,480,200),650*S,.8)}
def shot(out,view,w=600,spp=12):
    d,t,sc,ar=VW[view];d=V(d).normalized();cam=D.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=sc*max(1,ar);cam.clip_end=200;o=D.objects.new('c',cam);C.scene.collection.objects.link(o);o.location=V(t)+d*40
    if abs(d.z)>.99:o.rotation_euler=M(((0,1,0),(-1 if d.z>0 else 1,0,0),(0,0,1))).transposed().to_euler() if 0 else ((0,0,math.pi/2) if d.z>0 else (math.pi,0,math.pi/2))
    else:o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
    s=C.scene;s.camera=o;s.render.resolution_x=w;s.render.resolution_y=int(w*ar);s.cycles.samples=spp;s.render.filepath=out;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    t=time.time();build();print('parts',len(PARTS),'tris',sum(len(p.vertices)-2 for o in PARTS for p in o.data.polygons),round(time.time()-t,1));studio();W_=int(sys.argv[2]) if len(sys.argv)>2 else 900
    for v in sys.argv[1].split(','):shot(f'o_{v}.png',v,W_,int(sys.argv[3]) if len(sys.argv)>3 else 8)
    print('done',time.time()-t)
