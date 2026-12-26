"""マップで整備車両を走らせて撮る：maptest.py 出力.png [pc|land] [話]"""
import sys,threading,http.server,io,os;from playwright.sync_api import sync_playwright;from PIL import Image
P=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../pages/e1map'))
class Hd(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory=P,**k)
    def log_message(s,*a):0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hd);threading.Thread(target=srv.serve_forever,daemon=True).start();vp=(1366,768) if 'pc' in sys.argv else (860,400) if 'land' in sys.argv else (412,860);S=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']);er=[];g=b.new_context(viewport=dict(width=vp[0],height=vp[1]),device_scale_factor=1,**({} if 'pc' in sys.argv else dict(is_mobile=True,has_touch=True))).new_page()
    # 鳴った音の種類を数える（足音の録音は効果音ファイルの切り出し＝start(0,位置,長さ)）
    g.add_init_script("""window.SND=[];const B=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){SND.push(a.length>=3?'足音':'ノイズ');return B.apply(this,a)};const O=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(...a){SND.push('発振');return O.apply(this,a)};""")
    g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 and 'favicon' not in r.url else 0)
    g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.__ok',timeout=120000);g.wait_for_timeout(1500);g.evaluate("try{document.getElementById('cv').onpointerdown(new PointerEvent('pointerdown',{pointerId:99}))}catch(e){}")
    sh=lambda:S.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
    g.evaluate("__t.pick('mat')");g.wait_for_timeout(1500);sh()
    for want in('far','side','back','one'):
        g.evaluate('SND.length=0');r=g.evaluate("""w=>{const u=__t.U.mat,L=[...__t.range.values()].filter(n=>n.i!=u.i||n.j!=u.j);const f=w=='far'?n=>-n.j:w=='side'?n=>n.i-u.i+Math.abs(n.j-u.j)*.5:w=='back'?n=>n.j-u.j-Math.abs(n.i-u.i)*.1:n=>-(Math.abs(n.i-u.i)+Math.abs(n.j-u.j));let a=L[0];for(const n of L)if(f(n)>f(a))a=n;window.F=[];__t.walk(u,a);const t=()=>{F.push(u.fr);u.busy&&requestAnimationFrame(t)};t();return[u.i,u.j,a.i,a.j,a.n]}""",want)
        for k in range(3 if want!='one' else 1):g.wait_for_timeout(420);sh()
        g.wait_for_function("!__t.U.mat.busy",timeout=60000);F=g.evaluate('F');print(want,r,'コマ',len(set(F)),sorted(set(x[0] for x in F)),'音',{k:g.evaluate('SND').count(k) for k in('足音','発振','ノイズ')});g.wait_for_timeout(300)
    sh();print('エラー',er);b.close()
C=6 if vp[0]<500 else 3;w,h=S[0].size;s=min(1,(2400/C)/w);w,h=int(w*s),int(h*s);o=Image.new('RGB',(w*C,h*((len(S)+C-1)//C)))
for i,q in enumerate(S):o.paste(q.resize((w,h),3),(i%C*w,i//C*h))
o.save(sys.argv[1])
