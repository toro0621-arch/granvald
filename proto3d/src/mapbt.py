"""マップから戦闘を開いて確かめる（縦持ち・横画面ボタン・横持ち・PC）：python3 mapbt.py 出力.jpg"""
import sys,io,http.server,threading,functools,os
from PIL import Image
from playwright.sync_api import sync_playwright
P=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pages/e1map'))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=P));threading.Thread(target=sv.serve_forever,daemon=True).start();S=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h,mob,ls in(('縦持ち',412,860,1,0),('縦持ち＋横画面ボタン',412,860,1,1),('横持ち',860,400,1,0),('PC',1366,768,0,0)):
        c=b.new_context(viewport=dict(width=w,height=h),is_mobile=bool(mob),has_touch=bool(mob),device_scale_factor=1);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:r.status>=400 and 'favicon' not in r.url and er.append(f'{r.status} {r.url}'))
        g.goto(f'http://127.0.0.1:{sv.server_port}/');g.wait_for_function('window.__ok',timeout=90000);g.wait_for_selector('#va button:not([disabled])',timeout=90000,state='attached');g.wait_for_timeout(1500)
        if ls:g.evaluate("document.querySelector('#lsb').click()");g.wait_for_timeout(900)
        sh=lambda:S.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
        sh();g.evaluate("document.querySelectorAll('#va button')[0].click()");g.wait_for_selector('#bt.on',timeout=20000,state='attached');g.wait_for_timeout(1300);sh();f=[x for x in g.frames if 'battle2' in x.url][0];V=f.evaluate('[...__t.V,innerWidth,innerHeight,__t.K()]')
        f.evaluate("document.querySelector('#stage').click()");g.wait_for_function("!document.querySelector('#bt.on')&&!document.querySelector('#wipe.on')",timeout=120000);g.wait_for_timeout(600);sh();print(n,V,'はみ出し',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'残った印',g.evaluate("document.body.className"),'エラー',er)
        c.close()
    b.close()
H=560;S=[s.resize((round(s.width*H/s.height),H)) for s in S];W=max(sum(s.width+8 for s in S[i:i+3]) for i in range(0,12,3));o=Image.new('RGB',(W,H*4+24))
for r in range(4):
    x=0
    for s in S[r*3:r*3+3]:o.paste(s,(x,r*(H+8)));x+=s.width+8
o.save(sys.argv[1],quality=85)
