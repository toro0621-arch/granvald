"""ページの確認: pv.py 出力 幅 高さ 向き,向き…"""
import sys,threading,http.server,functools,re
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
    for v in vs:
        A='!' in v;v=v.replace('!','');g.get_attribute('#cel','aria-pressed')==('false' if A else 'true') and g.evaluate("document.querySelector('#cel').click()")
        n,_,t=v.partition('@');g.evaluate('([v,t])=>{__v.spin(false);__v.view(v,1);if(t!==""){if(isNaN(+t)){__v.mode(t);__v.set(0,0)}else{__v.mode("run");__v.set(+t,1)}__v.frame(.0001)}__v.frame(.0001)}',[n,t]);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
    im=Image.new('RGB',(sum(i.width for i in ims),ims[0].height));x=0
    for i in ims:im.paste(i,(x,0));x+=i.width
    im.save(out);b.close()
