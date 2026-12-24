import sys,os,time; sys.path.insert(0,'/home/claude/proto')
from anim import *
import hd; hd.on(); import cal_hd,zekt_hd
hd.GAIN=1.55; cal_hd.TW=1.7
from bpy_extras.object_utils import world_to_camera_view as w2c
name=sys.argv[1]; res=int(sys.argv[2]); smp=int(sys.argv[3]); out=sys.argv[4]; step=int(sys.argv[5]) if len(sys.argv)>5 else 1
os.makedirs(out,exist_ok=True); reset(); MATS.clear(); cam=scene((res,res),17.5,22,smp,(0,0,4.6)); catcher()
C.scene.cycles.max_bounces=2; C.scene.cycles.diffuse_bounces=1; C.scene.cycles.glossy_bounces=1
import body,hound_anim; hound_anim.add(); m=__import__('cal_up').make() if name=='cal' and not os.environ.get('OLD') else body.make(name); meta={}; Z={'cal':225}.get(name,45)
for o_ in D.objects:
    for q_ in o_.modifiers:
        if q_.type=='SOLIDIFY': q_.thickness*=1.35
ONE=os.environ.get('ONE')
def pt(v): C.view_layer.update(); q=w2c(C.scene,cam,v); return [round(q.x*17.5,3),round((1-q.y)*17.5,3)]
t0=time.time()
for an,fr in AN[name].items():
    if an.endswith('Mark'): meta[an]=fr; continue
    meta[an]=[]
    for i,p in enumerate(fr):
        o=m.pose(p,yaw=Z)
        if name=='cal': plume(m,M.Rotation(math.radians(Z),3,'Z')@V(p['wind']),p['ph'])
        w=p['wp']; h=o['hnR']; T_=hound_anim.tip(m,o,'shot' if an=='shot' else 'melee') if name=='hound' else (h@V(m.tip[w]),h@V(m.base[w])); meta[an].append(dict(tip=pt(T_[0]),base=pt(T_[1]),noz=[pt(o['tor']@V(n)) for n in m.noz],chest=pt(o['tor']@V((0,-1.3 if name=='hound' else -.9,1.7 if name=='hound' else 1.5)))))
        if i%step or (ONE and f'{an}{i}' not in ONE.split(',')): continue
        C.scene.render.filepath=f'{out}/{name}_{an}_{i:02d}.png'; bpy.ops.render.render(write_still=True)
meta['org']=pt(V((0,0,0))); json.dump(meta,open(f'{out}/{name}.json','w')); print('done',name,time.time()-t0)
