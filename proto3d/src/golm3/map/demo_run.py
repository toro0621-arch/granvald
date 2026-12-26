import sys,threading,http.server,functools,io;from playwright.sync_api import sync_playwright;from PIL import Image
class Hd(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='map',**k)
    def log_message(s,*a):0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hd);threading.Thread(target=srv.serve_forever,daemon=True).start();PC='pc' in sys.argv
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);er=[]
    c=b.new_context(viewport={'width':1400,'height':850} if PC else {'width':400,'height':860},device_scale_factor=1 if PC else 2,**({} if PC else dict(is_mobile=True,has_touch=True)));g=c.new_page()
    g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 else 0)
    g.add_init_script("window.NS=0;const o=AudioContext.prototype.createBufferSource;AudioContext.prototype.createBufferSource=function(){window.NS++;return o.call(this)}");g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.__ok',timeout=120000);g.wait_for_timeout(1500);ims=[]
    def sh():ims.append(Image.open(io.BytesIO(g.query_selector('#stage').screenshot())).convert('RGB'))
    g.evaluate("()=>{window.F=[];const t=()=>{const u=__t.U.f0;u.busy&&F.push(u.fr);requestAnimationFrame(t)};t()}")
    if not PC:
        for q in ('#mn','[data-mn]','#menu'):
            if g.query_selector(q):print('menu',q)
    B=g.locator('[data-f=f0]');print('見える',B.is_visible());open_=g.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.id+':'+b.textContent).slice(0,12)");print(open_)
    B.scroll_into_view_if_needed();B.click() if PC else B.tap()
    for k in range(11):g.wait_for_timeout(300);sh()
    g.wait_for_function('!__t.U.f0.busy',timeout=90000);g.wait_for_timeout(600);sh();print(g.evaluate("[__t.U.f0.busy,__t.U.f0.i,__t.U.f0.j]"));print('使ったコマ',len(set(g.evaluate('F'))),sorted(set(x[:2] for x in g.evaluate('F'))))
    print('足音の回数',g.evaluate('NS'),'エラー',er);b.close()
w,h=ims[0].size;s=560/h if not PC else 400/h;n=len(ims);cl=6 if not PC else 3;o=Image.new('RGB',(int(w*s)*cl,int(h*s)*((n+cl-1)//cl)))
for i,q in enumerate(ims):o.paste(q.resize((int(w*s),int(h*s))),(i%cl*int(w*s),i//cl*int(h*s)))
o.save('mt_pc.png' if PC else 'mt.png');ims[2].save('mt2.png');ims[-1].save('mt9.png');print(w,h)
