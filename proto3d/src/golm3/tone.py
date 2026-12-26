"""資料から色の濃淡（汚れ・日焼け）を取る。黄色と金属を別々に広げておく"""
import cv2,numpy as np
D_='/home/claude/z/gz/ref/';C={}
def field(name):
    if name in C:return C[name]
    im=cv2.imread(D_+name+'.jpg')[:,:,::-1].astype(np.float32)/255;lin=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4).astype(np.float32);lum=im.mean(2)
    yel=((im[:,:,0]-im[:,:,1])>.18);met=(~yel)&(lum<.55)&(lum>.13);dark=cv2.dilate((lum<.11).astype(np.uint8),np.ones((3,3)))>0;out={}
    for k,m in(('yel',yel&~dark),('met',met&~dark)):
        m=m.astype(np.float32);num=0;den=0
        for s,w in((1.6,1),(6,.03),(36,.0005)):num=num+w*cv2.GaussianBlur(lin*m[:,:,None],(0,0),s);den=den+w*cv2.GaussianBlur(m,(0,0),s)
        f=num/np.maximum(den,1e-7)[:,:,None];mean=(lin*m[:,:,None]).sum((0,1))/m.sum();out[k]=(f/mean).astype(np.float32)
    C[name]=out;return out
def paint(parts,sheet,maps,strength=.8):
    F=field(sheet)
    for o in parts:
        me=o.data;k='yel' if me.materials[0].name in('yel','yel2') else 'met' if me.materials[0].name in('met','met2','pipe') else None
        if k is None or 'tone' in me.attributes:continue
        if sheet=='weapon' and k=='met' and o['bone'] in('cannon','mt1','mt2','pack'):continue
        a=me.attributes.new('tone','FLOAT_COLOR','CORNER');f=F[k];H,W=f.shape[:2];buf=np.ones((len(me.loops),4),np.float32);CN=me.corner_normals
        for li,lp in enumerate(me.loops):
            n=CN[li].vector;w=(max(0,-n.y)**4+1e-6,n.x**4+1e-6,max(0,n.y)**4+1e-6);c=0
            for (x,y),q in zip(maps(me.vertices[lp.vertex_index].co),w):c=c+f[int(min(H-1,max(0,y))),int(min(W-1,max(0,x)))]*q
            buf[li,:3]=np.clip(c/sum(w),.35,1.9)**strength
        a.data.foreach_set('color',buf.ravel())
