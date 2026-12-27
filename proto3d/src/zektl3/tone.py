"""部位の資料から、面ごとの色の濃淡だけを取り出す。黒い線・背景を除いてならし、青と灰色を別々に広げておく"""
import cv2,numpy as np
D_='/home/claude/z/ln/ref/';C={}
def field(name):
    if name in C:return C[name]
    im=cv2.imread(D_+name+'.jpg')[:,:,::-1].astype(np.float32)/255;lin=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4).astype(np.float32)
    mx=im.max(2);mn=im.min(2);sat=(mx-mn)/np.maximum(mx,.01);lum=im.mean(2);blue=((im[:,:,2]-im[:,:,0])>.055)&(lum<.74)&(lum>.17);gray=(~blue)&(lum<.60)&(lum>.12)&((im[:,:,2]-im[:,:,0])<.06)
    dark=cv2.dilate((lum<.13).astype(np.uint8),np.ones((3,3)))>0;out={}
    for k,m in(('navy',blue&~dark),('gray',gray&~dark)):
        m=m.astype(np.float32);num=0;den=0
        for s,w in((3.0,1),(9,.03),(40,.0006)):num=num+w*cv2.GaussianBlur(lin*m[:,:,None],(0,0),s);den=den+w*cv2.GaussianBlur(m,(0,0),s)
        f=num/np.maximum(den,1e-7)[:,:,None];mean=(lin*m[:,:,None]).sum((0,1))/m.sum();out[k]=(f/mean).astype(np.float32)
    C[name]=out;return out
def paint(parts,sheet,maps,strength=.42):
    """maps(p)=(正面px,横px,背面px)。面の向きに合う図から色を取る"""
    import bpy
    if not strength:return
    F=field(sheet)
    for o in parts:
        me=o.data;k='navy' if me.materials[0].name in('navy','navy2','yel','yel2') else 'gray' if me.materials[0].name in('gray','gray2','met','met2') else None
        if k is None or 'tone' in me.attributes:continue
        a=me.attributes.new('tone','FLOAT_COLOR','CORNER');f=F[k];H,W=f.shape[:2];buf=np.ones((len(me.loops),4),np.float32)
        CN=me.corner_normals
        for li,lp in enumerate(me.loops):   # 向きに合わせて3枚の図をまぜる（境目を出さない）
            n=CN[li].vector;w=(max(0,-n.y)**4+1e-6,n.x**4+1e-6,max(0,n.y)**4+1e-6);c=0
            for (x,y),k in zip(maps(me.vertices[lp.vertex_index].co),w):c=c+f[int(min(H-1,max(0,y))),int(min(W-1,max(0,x)))]*k
            buf[li,:3]=np.clip(c/sum(w),.35,2.0)**strength
        a.data.foreach_set('color',buf.ravel())
