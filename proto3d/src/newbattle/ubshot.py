"""戦闘用の絵を撮る：GD=b btshot.py 出力フォルダ 倍率(1で高さ1000) [test] [real]"""
import sys,os,json
from scipy.ndimage import gaussian_filter
GAM,GAIN,SHD,SAT=1.10,.97,1.0,1.3
PF=dict(hound='h',golm='g',cannon='k',wolf='w',ehre='e',acker='a',lance='l',eisen='i',schutze='n')[os.environ['GD']];A_=sys.argv[1:];OUT=A_[0];KS=float(A_[1]);TEST='test' in A_;AN=0 if 'real' in A_ else 1;os.makedirs(OUT,exist_ok=True)
sys.argv=['x','o','64','64','x']
"""ページの確認: pv.py 出力 幅 高さ 向き,向き…"""
import os,sys,threading,http.server,functools,re
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/z/ub/sp/'+os.environ['GD'])
class Q(http.server.ThreadingHTTPServer):pass
H.log_message=lambda *a:0
srv=Q(('127.0.0.1',0),type('h',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'__init__':lambda s,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory='/home/claude/z/ub/sp/'+os.environ['GD'],**k)}));threading.Thread(target=srv.serve_forever,daemon=True).start()
out,W,HH,vs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(',')
from PIL import Image
import io
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':HH},device_scale_factor=float(sys.argv[5]) if len(sys.argv)>5 else 1)
    g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error',) else None);g.on('pageerror',lambda e:print('E',e))
    def rt(r):
        u=r.request.url;m=re.search(r'three@0\.170\.0/(.*)',u);r.fulfill(path='/home/claude/cal3d/node3/package/'+m[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
    g.route('**/cdn.jsdelivr.net/**',rt);g.goto(f'http://127.0.0.1:{srv.server_port}/index.html#still');g.wait_for_function('window.__ok',timeout=180000);ims=[]
    import base64,numpy as np;from PIL import Image
    F=json.load(open(os.environ.get('BT','zt.json')));PADX=int(os.environ.get('PADX','200'));Q=float(A_[1]);SS=1.7 if not TEST else 1.5;W8,H8=round((800+2*PADX)*Q),round(1000*Q)
    g.evaluate("([a,b,F])=>__bt.init(a,b,F)",[round(W8*SS),round(H8*SS),F]);J=[(n,) for n in F['f'] if n!='end']
    if os.environ.get('ONLY'):J=[j for j in J if re.fullmatch(os.environ['ONLY'],j[0])]
    for (n,) in J:
        us=g.evaluate("([n,q,p])=>__bt.shot(n,q,p)",[n,AN,PADX])
        ar=[np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(np.float32)/255 for u in us]
        m,sh=ar;c=m[...,:3];c=np.clip(c**GAM*GAIN,0,1);g_=c@np.float32([.3,.59,.11]);c=np.clip(g_[...,None]+(c-g_[...,None])*SAT,0,1);al=m[...,3:]
        dn=lambda x:np.asarray(Image.fromarray(x.astype(np.float32),'F').resize((W8,H8),Image.LANCZOS))
        s_=gaussian_filter(dn(sh[...,3]),3.0*Q)*SHD
        A=np.clip(dn(al[...,0]),0,1);P=np.stack([np.clip(dn(c[...,k]*al[...,0]),0,1) for k in range(3)],-1)
        o=A+s_*(1-A);sc=np.array([10,13,8])/255;P=P+sc*(s_*(1-A))[...,None]
        if PF=='w':        # 目の赤い光（明るい赤の所だけをにじませる）
            r_=P/np.maximum(A[...,None],.004);e_=((r_[...,0]>.90)&(r_[...,1]<.50)&(r_[...,2]<.35)&(A>.9)).astype(np.float32);g1,g2=gaussian_filter(e_,3*Q),gaussian_filter(e_,15*Q)
            gl=np.clip(g1*.30+g2*.95,0,1)*(1-e_);P=1-(1-np.clip(P,0,1))*(1-gl[...,None]*np.array([1.,.20,.08]));o=np.maximum(o,np.clip(gl*.85,0,1))
        rgb=np.where(o[...,None]>.004,P/np.maximum(o[...,None],.004),0)
        Image.fromarray((np.clip(np.concatenate([rgb,o[...,None]],2),0,1)*255+.5).astype(np.uint8),'RGBA').save(f'{OUT}/{PF}_{n}.png')
    b.close()
