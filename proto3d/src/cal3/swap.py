import sys;sys.argv=['x','x','412','860','x']
"""ページの確認: pv.py 出力 幅 高さ 向き,向き…"""
import threading,http.server,functools,re
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/cal3d/web')
class Q(http.server.ThreadingHTTPServer):pass
H.log_message=lambda *a:0
srv=Q(('127.0.0.1',0),type('h',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None,'__init__':lambda s,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory='/home/claude/cal3d/web',**k)}));threading.Thread(target=srv.serve_forever,daemon=True).start()
out,W,HH,vs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(',')
from PIL import Image
import io
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport={'width':W,'height':HH},device_scale_factor=float(sys.argv[5]) if len(sys.argv)>5 else 1)
    g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error',) else None);g.on('pageerror',lambda e:print('E',e))
    def rt(r):
        u=r.request.url;m=re.search(r'three@0\.170\.0/(.*)',u);r.fulfill(path='/home/claude/cal3d/node3/package/'+m[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
    g.route('**/cdn.jsdelivr.net/**',rt);g.goto(f'http://127.0.0.1:{srv.server_port}/index.html#still');g.wait_for_function('window.__ok',timeout=180000);ims=[]
    for a in ['rifle','mg','sword','run','stand','sword','rifle','stand']:
        g.click(f'[data-mode={a}]');mx=0;p=g.evaluate('__v.links()')
        for _ in range(16):
            g.evaluate('__v.frame(.04)');q=g.evaluate('__v.links()');mx=max(mx,max(sum((x-y)**2 for x,y in zip(p[k],q[k]))**.5 for k in q));p=q
        print(a,g.evaluate('__v.held()'),'最大の動き',round(mx,2))
    print('w',g.evaluate('document.documentElement.scrollWidth'));b.close()
