"""マップ用の絵を撮る：GD=r|w spshot.py 出力フォルダ 大きさ倍率 [test] [real]"""
import sys,os
from scipy.ndimage import gaussian_filter
GAM,GAIN,SHD=.86,1.12,1.0
A_=sys.argv[1:];OUT=A_[0];KS=float(A_[1]);TEST='test' in A_;AN=0 if 'real' in A_ else 1;os.makedirs(OUT,exist_ok=True)
sys.argv=['x','o','64','64','x']
"""ページの確認: pv.py 出力 幅 高さ 向き,向き…"""
import os,sys,threading,http.server,functools,re
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/z/am/sp/'+os.environ['GD'])
class Q(http.server.ThreadingHTTPServer):pass
H.log_message=lambda *a:0
srv=Q(('127.0.0.1',0),type('h',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'__init__':lambda s,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory='/home/claude/z/am/sp/'+os.environ['GD'],**k)}));threading.Thread(target=srv.serve_forever,daemon=True).start()
out,W,HH,vs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(',')
from PIL import Image
import io
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':HH},device_scale_factor=float(sys.argv[5]) if len(sys.argv)>5 else 1)
    g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error',) else None);g.on('pageerror',lambda e:print('E',e))
    def rt(r):
        u=r.request.url;m=re.search(r'three@0\.170\.0/(.*)',u);r.fulfill(path='/home/claude/z/zk/node_modules/three/'+m[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
    g.route('**/cdn.jsdelivr.net/**',rt);g.goto(f'http://127.0.0.1:{srv.server_port}/index.html#still');g.wait_for_function('window.__ok',timeout=180000);ims=[]
    import base64,numpy as np;from PIL import Image
    SS=2;g.evaluate("([p,k])=>__sp.init(p,k)",[640*SS,KS])
    if os.environ.get('SOFF'):g.evaluate('a=>{__sp.soff=a}',[float(x) for x in os.environ['SOFF'].split(',')])
    J=[]
    if 1:
        J+=[(f'i{d}_{f:02d}',d,'ready1' if f else 'ready',0) for d in range(8) for f in range(2 if d%2 else 1)]
        J+=[(f'r{d}_{i:02d}',d,'run',i/12) for d in(1,3,5,7) for i in range(12)]
    J+=[(f'w{d}_{i:02d}',d,'run',i/12) for d in(1,3,5,7) for i in range(12)]
    if TEST:J=[j for j in J if j[0] in('i0_00','i1_00','i2_00','i4_00','i7_00','r1_02','r7_00','r7_03','r7_06','r5_05','r3_08')]
    WHO=int(os.environ.get('WHO','0'));g.evaluate('i=>__who(i)',WHO)
    J=[j for j in J if j[0][0]!=os.environ.get('SKIP','r')]
    if os.environ.get('ONLY'):J=[j for j in J if re.match(os.environ['ONLY'],j[0])]
    for n,d,t,a in J:
        us=g.evaluate("([d,t,a,q])=>__sp.shot(d,t,a,q)",[d,t,a,AN])
        ar=[np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(np.float32)/255 for u in us]
        m,sh=ar;c=m[...,:3];c=np.clip(c**GAM*GAIN,0,1);al=m[...,3:]
        dn=lambda x:np.asarray(Image.fromarray(x.astype(np.float32),'F').resize((640,640),Image.LANCZOS))
        s_=gaussian_filter(dn(sh[...,3]),2.2)*SHD
        # 目とランプの赤い光を、まわりへにじませる
        gm=((c[...,0]>.97)&(c[...,1]>.22)&(c[...,1]<.50)&(c[...,2]<.32)&(al[...,0]>.9)).astype(np.float32);gm=dn(gm);H1=np.clip(gaussian_filter(gm,1.6)*1.1+gaussian_filter(gm,5.5)*2.6,0,1);core=np.clip(gaussian_filter(gm,.8)*1.7-.75,0,1)
        yy,xx=np.mgrid[0:640,0:640];s_=1-(1-s_)*(1-.30*np.exp(-(((xx-208.7)/105)**2+((yy-464.5)/34)**2)))
        A=np.clip(dn(al[...,0]),0,1);P=np.stack([np.clip(dn(c[...,k]*al[...,0]),0,1) for k in range(3)],-1)
        o=A+s_*(1-A);sc=np.array([10,13,8])/255;P=P+sc*(s_*(1-A))[...,None]
        h=np.clip(H1*.80,0,1);P=P*(1-h*.35)[...,None]+np.array([1.,.16,.07])*(h*.80)[...,None];o=np.clip(o+h*.55*(1-o),0,1);P=P+(np.array([1.,.86,.74])-P)*(core*.55)[...,None]
        rgb=np.where(o[...,None]>.004,P/np.maximum(o[...,None],.004),0)
        Image.fromarray((np.clip(np.concatenate([rgb,o[...,None]],2),0,1)*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/acker_{n}.png')
    b.close()
