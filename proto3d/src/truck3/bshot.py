"""戦闘用の絵を撮る：python bshot.py 出力フォルダ 倍率(1で高さ1000) 横の余白 [名前の正規表現]。コマは bposes.py、結果の点は truck.json"""
import sys,os,re,io,json,base64,threading,http.server,functools,numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
from playwright.sync_api import sync_playwright
import bposes as BP
OUT,Q,PAD=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);ONLY=sys.argv[4] if len(sys.argv)>4 else '.*';os.makedirs(OUT,exist_ok=True)
GAM,GAIN,SAT=float(os.environ.get('GAM','1.10')),float(os.environ.get('GAIN','.97')),float(os.environ.get('SAT','1.3'));SS=1.7;W8,H8=round((800+2*PAD)*Q),round(1000*Q)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='bweb',**k)
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
rd=lambda u:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(np.float32)/255
dn=lambda x:np.asarray(Image.fromarray(x.astype(np.float32),'F').resize((W8,H8),Image.LANCZOS))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('E',e));g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' and '404' not in m.text else 0)
    g.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/'+r.request.url.split('three@0.170.0/')[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}))
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html');g.wait_for_function('window.__ok',timeout=180000);g.evaluate('([a,b,c])=>__bt.init(a,b,c)',[round(W8*SS),round(H8*SS),PAD])
    O={n:dict(pt=g.evaluate('f=>__bt.shot(f,0,"p")',f)) for n,f in BP.F.items()};json.dump(dict(f=O),open('truck.json','w'))
    for n,f in BP.F.items():
        if not re.fullmatch(ONLY,n):continue
        P=A=0;an=BP.V[n]
        for a in an:
            m=rd(g.evaluate('([f,a])=>__bt.shot(f,a,"c")',[f,float(a)]));c=np.clip(m[...,:3]**GAM*GAIN,0,1);y=c@np.float32([.3,.59,.11]);c=np.clip(y[...,None]+(c-y[...,None])*SAT,0,1);P=P+c*m[...,3:]/len(an);A=A+m[...,3]/len(an)
        s=gaussian_filter(dn(rd(g.evaluate('([f,a])=>__bt.shot(f,a,"s")',[f,float(an[len(an)//2])]))[...,3]),3*Q)
        A=np.clip(dn(A),0,1);P=np.stack([np.clip(dn(P[...,k]),0,1) for k in range(3)],-1);o=A+s*(1-A);P=P+(np.array([10,13,8])/255)*(s*(1-A))[...,None]
        rgb=np.where(o[...,None]>.004,P/np.maximum(o[...,None],.004),0);Image.fromarray((np.clip(np.concatenate([rgb,o[...,None]],2),0,1)*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/t_{n}.png')
    b.close()
