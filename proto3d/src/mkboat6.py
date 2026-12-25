"""舟を分けて描く版 fboat.py を fmapw.py から作る。使い方：fboat.py <話> 5760 3180 11 x.png boats
→ bt<話>_<k>_c.png（舟なしの水。映りこみは残す）・bt<話>_<k>_s.png（舟だけ。透明）・bt<話>.json・wm<話>.png（舟なしの水の地図）"""
s=open('fmap6.py').read()
def r(a,b):
    global s; assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
r("build(); light()\n","""BT=[]; b0_=boat; p0_=put; bo_=[]
def boat(): p=b0_(); bo_.append(p); return p
def put(p,x,y,*a,**k):
    v=p0_(p,x,y,*a,**k)
    if any(p is q for q in bo_): BT.append((len(IDS),IDS[-1][1],list(IDS[-1][2])))
    return v
build(); light()
""")
i=s.index("if len(sys.argv)>5 and sys.argv[5]=='wm':"); j=s.index("elif len(sys.argv)>5:")
wm=s[i:j].split('\n',1)[1]
s=s[:i]+'''from bpy_extras.object_utils import world_to_camera_view as wcv
s_=C.scene; r_=s_.render; r_.use_border=True; r_.use_crop_to_border=True; C.view_layer.update(); J_=[]; BO=[D.objects[n] for _,_,ns in BT for n in ns]; print('舟',len(BT),len(BO),flush=True)
for k,(id_,y_,ns) in enumerate(BT):
    P_=[wcv(s_,s_.camera,D.objects[n].matrix_world@v.co) for n in ns for v in D.objects[n].data.vertices]; a=[p.x*W for p in P_]; b=[(1-p.y)*H for p in P_]
    J_.append(dict(id=id_,y=y_,r=[int(min(a))-34,int(min(b))-30,int(max(a))+34,int(max(b))+50],c=[(min(a)+max(a))/2,(min(b)+max(b))/2]))
json.dump(J_,open(f'bt{EP}.json','w'))
def go(k,f):
    x0,y0,x1,y1=J_[k]['r']; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H; r_.filepath=f; bpy.ops.render.render(write_still=True); print(f,time.time()-t0,flush=True)
for o in BO: o.visible_camera=False
for k in range(len(BT)): go(k,f'bt{EP}_{k}_c.png')
for o in BO: o.visible_camera=True
for o in D.objects:
    if o.type=='MESH' and o not in BO: o.is_holdout=True
r_.film_transparent=True; r_.image_settings.color_mode='RGBA'
for k in range(len(BT)): go(k,f'bt{EP}_{k}_s.png')
for o in D.objects: o.is_holdout=False
for o in BO: o.hide_render=True
r_.use_border=False; r_.resolution_x,r_.resolution_y=2880,1590; out=f'wm{EP}.png'
if 1:
'''+wm+"print('ALL')\n"
open('fboat6.py','w').write(s)
