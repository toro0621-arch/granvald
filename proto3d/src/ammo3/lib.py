import io,re,base64,json,numpy as np,cv2
from PIL import Image
from playwright.sync_api import sync_playwright
class Shop:
    def __enter__(s):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=s.g=s.b.new_page()
        g.on('console',lambda m:m.type=='error' and print('C',m.text[:300]));g.on('pageerror',lambda e:print('E',e))
        g.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='/home/claude/cal3d/node3/package/'+re.search(r'three@0\.170\.0/(.*)',r.request.url)[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}))
        g.route('http://a.test/**',lambda r:r.fulfill(path='/home/claude/ammo/'+(r.request.url.split('/')[-1] or 'r.html'),content_type='text/javascript' if r.request.url.endswith('.js') else 'model/gltf-binary' if 'glb' in r.request.url else 'text/html'))
        g.goto('http://a.test/r.html');g.wait_for_function('window.ok',timeout=60000);return s
    def shot(s,ink=2.2,crease=1.0,**o):
        """塗り＋線：形の外がわに太い黒線、角に細い黒線と、その上がわに明るい線（ロボの絵と同じ）"""
        k=o.pop('ss',3);w,h=o['w'],o['h'];o.update(w=w*k,h=h*k);c,n,z=[np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(np.float32)/255 for u in s.g.evaluate('o=>shot(o)',o)]
        al=(n[...,3]>.5).astype(np.float32);N=(n[...,:3]*2-1)*al[...,None];Z=np.where(al>0,(z[...,0]+z[...,1]/255)*50,200)
        E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(r)+1,)*2)
        dz=cv2.dilate(Z,E(1))-Z;sil=((dz>.9)&(al>0)).astype(np.float32)                              # 奥との段差（手前の物のふち）
        gx=np.abs(np.roll(N,-1,1)-np.roll(N,1,1)).sum(2);gy=np.abs(np.roll(N,-1,0)-np.roll(N,1,0)).sum(2);cr=((np.maximum(gx,gy)>.42)&(al>0)&(sil<.5)).astype(np.float32)
        cr*=cv2.erode(al,E(2));L=cv2.dilate(sil,E(max(1,ink*k/2-1)));C_=cv2.GaussianBlur(cv2.dilate(cr,E(max(0,crease*k/2-1))),(0,0),.5*k);C_=np.clip(C_*1.5,0,1)
        up=cv2.warpAffine(cr,np.float32([[1,0,-.6*k],[0,1,-1.5*k]]),(o['w'],o['h']));up=np.clip(cv2.GaussianBlur(up,(0,0),.55*k)*1.6,0,1)*al
        ao=np.clip(cv2.GaussianBlur(np.maximum(sil,cr*.8),(0,0),6*k)*1.6,0,.38)
        x=c[...,:3]*(1-ao[...,None]);lum=x.mean(2,keepdims=True);x=x+(np.clip(x*1.5+.14,0,1)-x)*(up*.55*(lum[...,0]>.10))[...,None]
        x=x*(1-.82*C_[...,None])+np.float32([.05,.045,.05])*.82*C_[...,None]
        O_=cv2.dilate(al,E(max(1,ink*k*.55)));L=np.maximum(L,0);x=x*(1-L[...,None])+np.float32([.045,.04,.045])*L[...,None]
        x=x*al[...,None]+np.float32([.045,.04,.045])*(1-al)[...,None]
        im=np.dstack([x*O_[...,None],O_]);im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA);a=im[...,3:];rgb=np.where(a>.003,im[...,:3]/np.maximum(a,.003),0)
        return Image.fromarray((np.dstack([rgb,a]).clip(0,1)*255+.5).astype(np.uint8),'RGBA')
    def __exit__(s,*a):s.b.close();s.p.stop()
