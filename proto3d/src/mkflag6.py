"""旗の布を分ける版 fflag6.py を作る。 fflag6.py <話> 5760 3180 11 x.png flags
→ fl_<話>_<k>_c.png（布なしの背景）・fl_<話>_<k>_i.npy（布なしの部品番号）・fl_<話>.json（布の場所と向き）"""
s=open('fmap6.py').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
r("exec(ep_ if EP=='8'","ep_=ep_.replace(\"ar.box('fl',(0,-.3,4.2),(1.6,.08,1.5));\",''); exec(ep_ if EP=='8'")
r("build(); light()\n","""FL=[]; fq_=[]; p0_=put; pb_=putbig
def flag(h=3.2,col='fl'):
    p=Pk(); p.box('wd',(0,0,h/2),(.12,.12,h)); fq_.append((p,dict(o=[.06,0,h-.05],h=1.0,l=1.72,k='f'))); return p
def put(p,x,y,*a,**k):
    v=p0_(p,x,y,*a,**k)
    for q,d in fq_:
        if q is p: FL.append((d,IDS[-1][1],IDS[-1][2][0]))
    return v
def putbig(p,x,y,*a,**k):
    v=pb_(p,x,y,*a,**k)
    if EP=='2' and (x,y)==(11.5,6.0): FL.append((dict(o=[-.8,-.3,4.95],h=1.5,l=1.6,k='b'),IDS[-1][1],None,(x,y)))
    return v
build(); light()
""")
i=s.index("if len(sys.argv)>5 and sys.argv[5]=='wm':"); j=s.index("elif len(sys.argv)>5:"); k=s.index("else:\n    if W>4000:")
ids=s[j:k].split('\n',1)[1]; cut=ids.index("s_.render.filepath=out;"); ids=ids[:cut]+"pass\n"
s=s[:i]+'''from bpy_extras.object_utils import world_to_camera_view as wcv
s_=C.scene; r_=s_.render; r_.use_border=True; r_.use_crop_to_border=True; C.view_layer.update(); J_=[]; print('旗',len(FL),flush=True)
def px(p): q=wcv(s_,s_.camera,p); return V((q.x*W,(1-q.y)*H))
for e in FL:
    d,y_=e[0],e[1]
    if e[2]: mw=D.objects[e[2]].matrix_world
    else: x_,yy=wpos(e[3][0],NY-1-e[3][1]); mw=M.Translation((x_,yy,gh(*e[3])))@M.Rotation(math.radians(45),4,'Z')
    o_=V(d['o']); f=lambda v:px(mw@(o_+V(v))); a=f((0,0,0)); ax,ay,az=[f(v)-a for v in((1,0,0),(0,1,0),(0,0,1))]
    P_=[f((x,yy,z)) for x in(-.1,d['l']+.15) for yy in(-.35,.35) for z in(.15,-d['h']-.15)]
    J_.append(dict(y=y_,k=d['k'],l=d['l'],h=d['h'],a=list(a),x=list(ax),yv=list(ay),z=list(az),r=[int(min(p.x for p in P_))-26,int(min(p.y for p in P_))-22,int(max(p.x for p in P_))+26,int(max(p.y for p in P_))+24]))
json.dump(J_,open(f'fl_{EP}.json','w')); print(J_,flush=True)
def bd(k): x0,y0,x1,y1=J_[k]['r']; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=x0/W,x1/W,1-y1/H,1-y0/H
for k in range(len(J_)): bd(k); r_.filepath=f'fl_{EP}_{k}_c.png'; bpy.ops.render.render(write_still=True); print('c',k,time.time()-t0,flush=True)
if 1:
'''+ids+'''    for k in range(len(J_)):
        bd(k); f_=f'/home/claude/proto/fl_{EP}_{k}_i.exr'; s_.render.filepath=f_; bpy.ops.render.render(write_still=True); im=D.images.load(f_); w_,h_=im.size; a=np.empty(w_*h_*4,'f'); im.pixels.foreach_get(a); a=a.reshape(h_,w_,4)[::-1]; np.save(f'fl_{EP}_{k}_i.npy',np.where(a[...,3]>.5,np.rint(a[...,0]*1000),0).astype('int16')); print('i',k,w_,h_,flush=True)
print('ALL')
'''
open('fflag6.py','w').write(s)
