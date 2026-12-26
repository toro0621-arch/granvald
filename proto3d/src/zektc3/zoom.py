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
    V={'F': '[[0,.02,1],[0,3.1,0],16.5]', 'R': '[[-1,.02,0],[0,3.1,0],16.5]', 'L': '[[1,.02,0],[0,3.1,0],16.5]', 'B': '[[0,.02,-1],[0,3.1,0],16.5]', 'Q': '[[-.7,.12,1],[0,3.1,0],16.5]', 'P': '[[.7,.15,-1],[0,3.1,0],16.5]', 'hd': '[[-.45,.2,-1],[-.6,5.35,-.85],3.6]','hs':'[[-1,.05,-.3],[-.6,5.35,-.85],3.6]','he':'[[-.3,.25,1],[0,5.6,.3],3.0]','hf':'[[-1,.3,-.4],[0,5.6,.3],3.2]', 'ch': '[[.35,.05,1],[0,4.5,0],5.6]', 'bk': '[[.35,.15,-1],[0,4.6,-.4],6]', 'dr': '[[-1,.05,.55],[-1.3,3.4,.4],5.6]', 'gl': '[[.6,.08,1],[1.45,3.4,.3],4.6]', 'lg': '[[-.6,.12,1],[-.8,1.7,.1],6]', 'lb': '[[-.6,.12,-1],[-.8,1.4,0],6]', 'ft': '[[-.7,.3,1],[-.9,.5,.2],3.6]'}
    pg.add_style_tag(content='#ui,h1{opacity:0}')
    pg.evaluate("k=>__pose(k)",float(os.environ.get('POSE','0')))
    for v in views:
        pg.evaluate("a=>{__v.V.z=a;__v.spin(false);__v.view('z',1);__v.frame();__v.frame()}",eval(V[v]));ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    b.close()
o=Image.new('RGB',(sum(i.width for i in ims),h));x=0
for i in ims:o.paste(i,(x,0));x+=i.width
o.save(sys.argv[1])
