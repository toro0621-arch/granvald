"""戦闘の画面を並べて見る：python3 bts.py 出力.jpg 幅x高さ コマの間隔 場面,…（場面＝味方_相手_攻める側a|b_武器_結果hit|miss|kill。両方の攻撃は a_melee+b_melee のように +。防御は最後に _g）"""
import sys,io,http.server,threading,functools,os
from PIL import Image,ImageDraw
from playwright.sync_api import sync_playwright
P=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pages/e1map'))
out,vp,gap,sc=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4].split(',');W,H=map(int,vp.split('x'));CW=int(sys.argv[5]) if len(sys.argv)>5 else 430;C=int(sys.argv[6]) if len(sys.argv)>6 else 5
HP=dict(cal=4000,bru=2200,otto=2200,mat=3000,cla=2400,leo=3000,lan=2600,nin=2600,zekt=2200,hound=1500,golm=5000,graywolf=5500,ehre=4500,eisen=7000,acker=1400)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=P));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=1);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:m.type=='error' and er.append(m.text));g.on('requestfailed',lambda r:er.append('NG '+r.url));g.on('response',lambda r:r.status>=400 and 'favicon' not in r.url and er.append(f'{r.status} {r.url}'))
    g.goto(f'http://127.0.0.1:{sv.server_port}/battle2/index.html');g.wait_for_function('window.__ok',timeout=90000);g.wait_for_timeout(2500);S=[]
    for n in sc:
        al,fo,rest=n.split('_',2);T=[]
        for t in rest.split('+'):
            gd=t.endswith('_g');t=t[:-2] if gd else t;sd,w,rs=(t.split('_')+['hit'])[:3];hp=HP[fo] if sd=='a' else HP[al];T.append(dict(k='cal' if sd=='a' else 'zekt',w=w,hit=rs!='miss',dmg=0 if rs=='miss' else hp if rs=='kill' else round(hp*.35),guard=gd))
        g.evaluate("([al,fo,T,A,F])=>{window.__man=1;window.onunhandledrejection=e=>console.error(e.reason?.stack||e.reason);window.__done=0;postMessage({t:'battle',ally:al,cal:{hp:A,max:A},zekt:{hp:F,max:F},turns:T,snd:false,foe:{m:fo,name:fo}},'*')}",[al,fo,T,HP[al],HP[fo]]);g.wait_for_timeout(1500);i=0
        while i<900:
            if g.evaluate("async()=>{__t.tick(1/30);__t.draw();await new Promise(r=>setTimeout(r));return window.__done}"):break
            if gap and i%gap==0:
                g.wait_for_timeout(12);q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=80)));q=q.resize((CW,round(CW*H/W)));ImageDraw.Draw(q).text((CW//2-20,2),f'{n[:9]} {i/30:.1f}',fill='yellow');S.append(q)
            i+=1
        print(n,'秒',round(i/30,1),'完了' if i<900 else '終わらない');g.wait_for_timeout(600)
    print('エラー',er);b.close()
if S:
    h=S[0].height;o=Image.new('RGB',(CW*C,h*((len(S)+C-1)//C)))
    for i,q in enumerate(S):o.paste(q,(i%C*CW,i//C*h))
    o.save(out,quality=85)
