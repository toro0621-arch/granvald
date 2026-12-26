"""マップ用の絵を撮る：mapshot.py 出力フォルダ 大きさ [test]"""
import sys,os,re,io,base64,threading,http.server,functools,numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
from playwright.sync_api import sync_playwright
OUT,KS=sys.argv[1],float(sys.argv[2]);TEST='test' in sys.argv;os.makedirs(OUT,exist_ok=True);GAM,GAIN,SHD=.86,1.12,1.0;SS=2
W=re.findall(r'^WHEELS (.*)',open('b3.log').read(),re.M)[-1]
s=open('sp.html').read().replace('__WHEELS__',W).replace('__GAIN__',os.environ.get('GN','1.10,1.13,1.18'));open('web/_sp.html','w').write(s)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
# (名前, 向き, 車輪の角度のならび, 上下, 前後の傾き, 左右の傾き)
A=np.pi/4;J=[(f'i{d}_00',d,[0],0,0,0) for d in range(8)]
for d in(1,3,5,7):
    for i in range(8):
        t=2*np.pi*i/8;J.append((f'w{d}_{i:02d}',d,[A*(i+q) for q in(-.30,-.15,0,.15,.30)],.030*np.sin(t)+.016*np.sin(2*t+1),.0062*np.sin(t+1.1),.0085*np.sin(t+2.2)))
    J+=[(f'b{d}_00',d,[0],-.035,-.020,0),(f'b{d}_01',d,[0],-.045,.026,0),(f'b{d}_02',d,[0],.018,-.009,0)]   # 発進で尻が沈む・止まって前が沈む・もどる
if TEST:J=[j for j in J if j[0] in('i0_00','i1_00','w1_03','i3_00','b7_01','i2_00')]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('E',e));g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else 0)
    g.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='node_modules/three/'+r.request.url.split('three@0.170.0/')[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}))
    g.goto(f'http://127.0.0.1:{sv.server_port}/_sp.html');g.wait_for_function('window.__ok',timeout=180000);g.evaluate('([a,b])=>__sp.init(a,b)',[640*SS,KS])
    rd=lambda u:np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(np.float32)/255
    dn=lambda x:np.asarray(Image.fromarray(x.astype(np.float32),'F').resize((640,640),Image.LANCZOS))
    for n,d,an,up,pt,rl in J:
        P=0;A_=0
        for a in an:   # 車輪は回りながら写る（ぶれ）
            m=rd(g.evaluate('([a,b,c,d,e])=>__sp.shot(a,b,c,d,e,"c")',[d,float(a),float(up),float(pt),float(rl)]));P=P+np.clip(m[...,:3]**GAM*GAIN,0,1)*m[...,3:]/len(an);A_=A_+m[...,3]/len(an)
        sh=rd(g.evaluate('([a,b,c,d,e])=>__sp.shot(a,b,c,d,e,"s")',[d,float(an[len(an)//2]),float(up),float(pt),float(rl)]))
        s_=gaussian_filter(dn(sh[...,3]),2.2)*SHD;yy,xx=np.mgrid[0:640,0:640]
        th=d*np.pi/4;ux,uy=np.sin(th),np.cos(th)*.375;q=0      # 車の下の、地面に近い所のやわらかい影
        for t in np.linspace(-3.6,3.6,9):q=np.maximum(q,np.exp(-(((xx-320-t*ux*36.57*KS)/62)**2+((yy-476-t*uy*36.57*KS)/30)**2)))
        s_=1-(1-s_)*(1-.30*q)
        a=np.clip(dn(A_),0,1);c=np.stack([np.clip(dn(P[...,k]),0,1) for k in range(3)],-1);o=a+s_*(1-a);c=c+(np.array([10,13,8])/255)*(s_*(1-a))[...,None]
        rgb=np.where(o[...,None]>.004,c/np.maximum(o[...,None],.004),0);Image.fromarray((np.clip(np.concatenate([rgb,o[...,None]],2),0,1)*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/truck_{n}.png')
    b.close()
os.remove('web/_sp.html');print(len(J))
