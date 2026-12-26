"""スマホ・横持ち・PC で開いて、ボタンを押して撮る"""
import threading,http.server,functools,io,sys
from playwright.sync_api import sync_playwright
from PIL import Image
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='web',**k)
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();S=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for w,h in((400,800),(320,568),(844,390)):
        g=b.new_page(viewport=dict(width=w,height=h));er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else 0)
        g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path='node_modules/three/'+r.request.url.split('three@0.170.0/')[1],content_type='text/javascript'))
        g.goto(f'http://127.0.0.1:{sv.server_port}/index.html#still',timeout=90000);g.wait_for_function('window.__ok',timeout=120000)
        def sh(v,gn=None,cl=None):
            if cl:g.evaluate("i=>document.querySelector(i).click()",cl)
            g.evaluate("([v,n])=>{__v.spin(false);__v.view(v,1);if(n)__gn(...n);__v.frame();if(n){__gn(...n)};__v.frame()}",[v,gn]);S.append(Image.open(io.BytesIO(g.screenshot(timeout=90000))).convert('RGB'))
        sh('斜め');
        if w==400:
            sh('横');sh('裏側');g.evaluate("document.querySelector('#whl').click();document.querySelector('#gnb').click()")
            for _ in range(12):g.evaluate("__v.frame()");g.wait_for_timeout(60)
            sh('機銃');sh('斜め',None,'#cmp')
        print(w,h,'はみ出し',g.evaluate("document.documentElement.scrollWidth-innerWidth"),[round(g.evaluate(f"(e=>e.scrollWidth-e.clientWidth)(document.querySelectorAll('.row')[{i}])")) for i in(0,1)],'エラー',er);g.close()
    b.close()
H=800;o=Image.new('RGB',(sum(i.width+6 for i in S),H));x=0
for i in S:o.paste(i,(x,0));x+=i.width+6
o.save('/tmp/ui.png')
