import threading,http.server,functools,io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='web');H.log_message=lambda *a:0
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{srv.server_port}/index.html#still'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);er=[]
    pg=b.new_page(viewport={'width':390,'height':780});pg.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0);pg.on('pageerror',lambda e:er.append(str(e)));pg.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 and 'favicon' not in r.url else 0)
    pg.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/'+r.request.url.split('three@0.170.0/')[1],content_type='text/javascript'))
    pg.goto(U);pg.wait_for_function('window.__ok',timeout=120000);ims=[]
    def sh(n=1):
        for _ in range(n):pg.evaluate("__v.frame()");pg.wait_for_timeout(45)
        ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    for n in pg.evaluate("Object.keys(__v.V)"):
        pg.evaluate("n=>[...document.querySelectorAll('#views button')].find(b=>b.textContent===n).click()",n);sh(24)
        if pg.evaluate("document.querySelector('#views [aria-pressed=true]')?.textContent")!=n:print('NG',n)
    A="[...document.querySelectorAll('.row:not(#views) button')].find(b=>b.id==='aim').click()";pg.evaluate(A)
    for n in pg.evaluate("[...document.querySelectorAll('#views button')].map(b=>b.textContent)"):
        pg.evaluate("n=>[...document.querySelectorAll('#views button')].find(b=>b.textContent===n).click()",n);sh(24)
    pg.evaluate(A);sh(24)
    ids=pg.evaluate("[...document.querySelectorAll('.row:not(#views) button')].map(b=>b.textContent)")
    for t in ids:
        if t=='回す':continue
        c="t=>[...document.querySelectorAll('.row:not(#views) button')].find(b=>b.textContent===t).click()"
        pg.evaluate(c,t);sh(14);pg.evaluate(c,t);pg.evaluate("__v.frame()")
    print('はみ出し',pg.evaluate("document.documentElement.scrollWidth>innerWidth"),pg.evaluate("[...document.querySelectorAll('.row')].map(r=>[r.scrollWidth,r.clientWidth])"),'最後',pg.evaluate("[...document.querySelectorAll('[aria-pressed]')].filter(b=>b.getAttribute('aria-pressed')=='true').map(b=>b.textContent)"),'エラー',er);b.close()
c=7;o=Image.new('RGB',(390*c,780*((len(ims)+c-1)//c)))
for i,m in enumerate(ims):o.paste(m,(i%c*390,i//c*780))
o.save('v/btn.png')
