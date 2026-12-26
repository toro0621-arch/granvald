"""できたページを開いて、いろいろな向きを撮る"""
import sys,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
from PIL import Image
import io
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='web');H.log_message=lambda *a:0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
w,h=int(sys.argv[2]),int(sys.argv[3]);views=sys.argv[4].split(',')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':w,'height':h});pg.on('console',lambda m:print('C',m.text[:200]) if m.type=='error' else 0);pg.on('pageerror',lambda e:print('E',e))
    for f in('three.module.js','three.core.js'):pass
    pg.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/'+r.request.url.split('three@0.170.0/')[1],content_type='text/javascript'))
    pg.goto('http://127.0.0.1:8123/index.html#still');pg.wait_for_function('window.__ok',timeout=90000);ims=[]
    pg.evaluate("k=>__pose(k)",float(os.environ.get('POSE','0')))
    for v in views:
        pg.evaluate("v=>{__v.spin(false);__v.view(v,1);__v.frame()}",v);pg.wait_for_timeout(100);pg.evaluate("__v.frame()");ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    b.close()
o=Image.new('RGB',(sum(i.width for i in ims),h));x=0
for i in ims:o.paste(i,(x,0));x+=i.width
o.save(sys.argv[1])
