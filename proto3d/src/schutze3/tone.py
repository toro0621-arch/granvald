"""部位の資料から、面ごとの明るさのムラだけを取り出す（鉄だけ）"""
import cv2,numpy as np
D_='/home/claude/z/sz/ref/';C={}
def field(name):
    if name in C:return C[name]
    im=cv2.imread(D_+name+'.jpg')[:,:,::-1].astype(np.float32)/255;lin=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4).astype(np.float32)
    mx=im.max(2);mn=im.min(2);sat=(mx-mn)/np.maximum(mx,.01);lum=im.mean(2);m=(sat<.22)&(lum<.76)&(lum>.17);m=cv2.erode(m.astype(np.uint8),np.ones((3,3))).astype(np.float32);num=0;den=0
    for s,w in((1.2 if name=='head2' else 2.2,1),(8,.03),(40,.0006)):num=num+w*cv2.GaussianBlur(lin*m[:,:,None],(0,0),s);den=den+w*cv2.GaussianBlur(m,(0,0),s)
    f=num/np.maximum(den,1e-7)[:,:,None];C[name]=(f/((lin*m[:,:,None]).sum((0,1))/m.sum())).astype(np.float32);return C[name]
def paint(parts,sheet,maps,strength=.40):
    f=field(sheet);H,W=f.shape[:2]
    for o in parts:
        me=o.data
        if me.materials[0].name not in('yel','yel2','met','hm','hr') or 'tone' in me.attributes:continue
        a=me.attributes.new('tone','FLOAT_COLOR','CORNER');buf=np.ones((len(me.loops),4),np.float32);CN=me.corner_normals
        for li,lp in enumerate(me.loops):
            n=CN[li].vector;w=(max(0,-n.y)**4+1e-6,n.x**4+1e-6,max(0,n.y)**4+1e-6);c=0
            for (x,y),k in zip(maps(me.vertices[lp.vertex_index].co),w):c=c+f[int(min(H-1,max(0,y))),int(min(W-1,max(0,x)))]*k
            buf[li,:3]=np.clip(c/sum(w),.35,1.9)**strength
        a.data.foreach_set('color',buf.ravel())
