"""空薬莢の立体モデルから、戦闘で使う「回りながら飛ぶ」24コマを撮る → c_case.webp（8×3コマ、1コマ300×300）"""
import sys,io,re,base64,threading,http.server;from PIL import Image,ImageFilter;from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k):super().__init__(*a,directory='sp',**k)
    def log_message(s,*a):0
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start();N=24;A=Image.new('RGBA',(2400,900))
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page();g.on('pageerror',lambda e:print('E',e))
    g.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='/home/claude/z/zk/node_modules/three/'+re.search(r'three@0\.170\.0/(.*)',r.request.url)[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}))
    g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function('window.ok',timeout=60000)
    for i in range(N):
        im=Image.open(io.BytesIO(base64.b64decode(g.evaluate('i=>shot(i,24)',i).split(',')[1]))).convert('RGBA')
        a=im.getchannel('A');e=a.filter(ImageFilter.MaxFilter(7));o=Image.new('RGBA',im.size,(26,16,8,255));o.putalpha(e);o.alpha_composite(im)   # 細いふち取り（煙の上でも見えるように）
        o=o.convert('RGBa').resize((300,300),Image.LANCZOS).convert('RGBA');bb=o.getbbox();assert min(bb[0],bb[1],300-bb[2],300-bb[3])>1,bb;A.paste(o,(i%8*300,i//8*300))
        if i==0:print('長さ(px)',bb)
    b.close()
A.save(sys.argv[1],'WEBP',quality=88,method=6,alpha_quality=92);q=Image.new('RGBA',A.size,(120,135,100,255));q.alpha_composite(A);q.convert('RGB').resize((1600,600)).save('sheet.png')
