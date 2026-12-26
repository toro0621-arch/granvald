from model import *
build();check()
R=M.Translation(AXE_BACK)@M.Rotation(math.pi/2,4,'Z')@M.Translation(-AXP)
ax=[o for o in PARTS if o['bone']=='axe']
for o in ax:o.data.transform(R)
for o in PARTS:
    if o['bone'] in('axe',)+VAR:continue
    for a in ax:
        k=bvh(a).overlap(bvh(o))
        if k:print('HIT',o['bone'],o.data.materials[0].name,len(k),[round(q,2) for q in o.data.polygons[k[0][1]].center])
for a,b in(('arm_L','fore_L'),('arm_R','fore_R'),('rifle','fore_R'),('rifle','thigh_R'),('fore_L','axe'),('hand_L','axe'),('hand_R','rifle'),('head','body'),('fskirt_R','thigh_R'),('foot_R','shin_R'),('pod','shoulder_R'),('pod','head')):clash(a,b)
