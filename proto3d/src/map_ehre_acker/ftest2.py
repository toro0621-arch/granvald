import sys,threading,http.server,functools,io;from playwright.sync_api import sync_playwright;from PIL import Image
class Hd(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='/home/claude/z/nm',**k)
    def log_message(s,*a):0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hd);threading.Thread(target=srv.serve_forever,daemon=True).start();PC='pc' in sys.argv;KK,MM=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);er=[]
    c=b.new_context(viewport={'width':1400,'height':850} if PC else {'width':400,'height':860},device_scale_factor=1 if PC else 2,**({} if PC else dict(is_mobile=True,has_touch=True)));g=c.new_page()
    g.on('pageerror',lambda e:er.append(str(e)));g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 else 0)
    g.add_init_script("window.NS=0;const o=AudioContext.prototype.createBufferSource;AudioContext.prototype.createBufferSource=function(){window.NS++;return o.call(this)}");g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.__ok',timeout=120000);g.wait_for_timeout(1500);ims=[];g.evaluate('__t.setMap(%MM%)');g.wait_for_function(".replace('%KK%',KK).replace('%MM%',MM)__t.cur==%MM%&&!__t.busy&&Object.values(__t.U).some(u=>u.k=='%KK%'.replace('%KK%',KK).replace('%MM%',MM))",timeout=120000);g.wait_for_timeout(2500);ID=g.evaluate("Object.values(__t.U).find(u=>u.k=='%KK%').id".replace('%KK%',KK).replace('%MM%',MM))
    g.evaluate('i=>{window.ID=i}',ID)
    g.evaluate("()=>{const u=__t.U[ID];const a=__t.U.bru;let c;for(const[p,q]of[[-1,1],[-2,0],[-1,2],[0,2],[-2,1]]){const i=a.i+p,j=a.j+q;if(__t.cells.has(i+','+j)&&!Object.values(__t.U).some(z=>z.i==i&&z.j==j)){c=[i,j];break}}const[i,j]=c;Object.assign(u,{i,j,x:__t.wx(i,j),y:__t.wy(i,j),ky:__t.wy(i,j),h:__t.cells.get(i+','+j)});__t.pick('bru');}")
    def sh():ims.append(Image.open(io.BytesIO(g.query_selector('#stage').screenshot())).convert('RGB'))
    g.wait_for_timeout(1800)
    for d in(0,1,7,4):
        g.evaluate('d=>{const u=__t.U[ID];u.d=d;u.fr="i"+d+"_00"}',d);g.wait_for_timeout(500);sh()
    print(er);b.close()
o=Image.new('RGB',(ims[0].width*4,ims[0].height))
for i,q in enumerate(ims):o.paste(q,(i*q.width,0))
o.save(KK+'_front.png')
