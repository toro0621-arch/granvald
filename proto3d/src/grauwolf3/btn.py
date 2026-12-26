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
    sh=lambda:(pg.evaluate("__v.frame()"),ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')))
    names=pg.evaluate("Object.keys(__v.V)")
    for n in names:
        pg.evaluate("n=>[...document.querySelectorAll('#views button')].find(b=>b.textContent===n).click()",n)
        for _ in range(24):pg.wait_for_timeout(45);pg.evaluate("__v.frame()")
        if n in('斜め','ガトリング','手'):sh()
        if pg.evaluate("document.querySelector('#views [aria-pressed=true]')?.textContent")!=n:print('NG',n)
    pg.evaluate("__v.view('ガトリング',1)");q0=pg.evaluate("__gat()");pg.click('#gat')
    for _ in range(30):pg.wait_for_timeout(20);pg.evaluate("__v.frame()")
    q1=pg.evaluate("__gat()");sh();pg.click('#gat')
    for _ in range(140):pg.wait_for_timeout(25);pg.evaluate("__v.frame()")
    q2=pg.evaluate("__gat()");pg.evaluate("__v.frame()");print('銃身',[round(x,2) for x in q0],[round(x,2) for x in q1],'止まった',q2==pg.evaluate("__gat()"))
    pg.click('[data-part=sword]');pg.click('[data-part=cl_F]');pg.evaluate("__v.view('正面',1)");sh();pg.click('[data-part=sword]');pg.click('[data-part=cl_F]')
    pg.click('#cmp');pg.wait_for_timeout(400);pg.evaluate("__v.view('大剣',1)");pg.wait_for_timeout(400);sh();pg.evaluate("__v.view('正面',1)");pg.wait_for_timeout(300);sh();pg.click('#spin');print('回す',pg.get_attribute('#spin','aria-pressed'))
    print('はみ出し',pg.evaluate("document.documentElement.scrollWidth>innerWidth"),pg.evaluate("[...document.querySelectorAll('.row')].map(r=>[r.scrollWidth,r.clientWidth])"))
    b.close()
o=Image.new('RGB',(sum(i.width for i in ims),h));x=0
for i in ims:o.paste(i,(x,0));x+=i.width
o.save(sys.argv[1])
