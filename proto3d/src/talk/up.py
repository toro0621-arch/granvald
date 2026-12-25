import onnxruntime as o,numpy as np
S=o.InferenceSession('/home/claude/proto/talk/a6.onnx',providers=['CPUExecutionProvider'])
def up(im,t=240,p=12):
    """RGB uint8 -> 4倍"""
    h,w=im.shape[:2]; out=np.zeros((h*4,w*4,3),np.uint8); a=np.pad(im,((p,p),(p,p),(0,0)),'reflect')
    for y in range(0,h,t):
        for x in range(0,w,t):
            hh,ww=min(t,h-y),min(t,w-x); b=a[y:y+hh+2*p,x:x+ww+2*p].astype(np.float32)/255
            r=S.run(None,{'x':b.transpose(2,0,1)[None]})[0][0].transpose(1,2,0)
            out[y*4:(y+hh)*4,x*4:(x+ww)*4]=(np.clip(r[p*4:(p+hh)*4,p*4:(p+ww)*4],0,1)*255+.5).astype(np.uint8)
    return out
