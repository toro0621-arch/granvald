import sys,threading,http.server,functools,io;from playwright.sync_api import sync_playwright;from PIL import Image
class Hd(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='map',**k)
    def log_message(s,*a):0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hd);threading.Thread(target=srv.serve_forever,daemon=True).start();PC='pc' in sys.argv
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);er=[]
    c=b.new_context(viewport={'width':1400,'height':850} if PC else {'width':400,'height':860},device_scale_factor=1 if PC else 2,**({} if PC else dict(is_mobile=True,has_touch=True)));g=c.new_page()
    g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 else 0)
    g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.__ok',timeout=120000);g.wait_for_timeout(1500);g.evaluate("__t.setMap(2)");g.wait_for_function('__t.cur==2&&!__t.busy&&__t.U.cla',timeout=120000);g.wait_for_timeout(2500);ims=[]
    def sh():ims.append(Image.open(io.BytesIO(g.query_selector('#stage').screenshot())).convert('RGB'))
    g.evaluate("__t.pick('cla')");g.wait_for_timeout(1800);sh()
    for want in('far','side','one'):
        r=g.evaluate("""w=>{const u=__t.U.cla,L=[...__t.range.values()];if(!L.length)return'なし';const f=w=='far'?n=>-(n.j)*1+(-Math.abs(n.i-u.i))*.2:w=='side'?n=>n.i-u.i-Math.abs(n.j-u.j)*.3:n=>-(Math.abs(n.i-u.i)+Math.abs(n.j-u.j));let a=L[0];for(const n of L)if((n.i!=u.i||n.j!=u.j)&&(f(n)>f(a)||(a.i==u.i&&a.j==u.j)))a=n;window.F=[];window.W=__t.walk(u,a);const t=()=>{F.push(u.fr);u.busy&&requestAnimationFrame(t)};t();return[u.i,u.j,a.i,a.j,a.n]}""",want);print(want,r)
        for k in range(3 if want!='one' else 1):g.wait_for_timeout(450);sh()
        g.wait_for_function("!__t.U.cla.busy",timeout=60000);print(' 使ったコマ',len(set(g.evaluate('F'))),sorted(set(x[:2] for x in g.evaluate('F'))));g.wait_for_timeout(300)
    # 敵と並べて
    g.evaluate("""()=>{const f=__t.U.f0,u=__t.U.cla;const i=f.i-1,j=f.j;Object.assign(u,{i,j,x:__t.wx(i,j),y:__t.wy(i,j),ky:__t.wy(i,j),h:__t.cells.get(i+','+j)});__t.pick('cla');}""");g.wait_for_timeout(1800);sh()
    print('エラー',er);b.close()
w,h=ims[0].size;s=560/h if not PC else 400/h;n=len(ims);cl=n if not PC else 3;o=Image.new('RGB',(int(w*s)*cl,int(h*s)*((n+cl-1)//cl)))
for i,q in enumerate(ims):o.paste(q.resize((int(w*s),int(h*s))),(i%cl*int(w*s),i//cl*int(h*s)))
o.save('mt_pc.png' if PC else 'mt.png');ims[2].save('mt2.png');ims[-1].save('mt9.png');print(w,h)
