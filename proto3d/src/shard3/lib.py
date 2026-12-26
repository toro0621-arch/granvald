import io,re,base64,json
from PIL import Image
from playwright.sync_api import sync_playwright
class Shop:
    def __enter__(s):
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=s.g=s.b.new_page()
        g.on('console',lambda m:m.type=='error' and print('C',m.text[:300]));g.on('pageerror',lambda e:print('E',e))
        g.route('**/cdn.jsdelivr.net/**',lambda r:r.fulfill(path='/home/claude/cal3d/node3/package/'+re.search(r'three@0\.170\.0/(.*)',r.request.url)[1],content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'}))
        g.route('http://a.test/**',lambda r:r.fulfill(path='/home/claude/shard/'+(r.request.url.split('/')[-1] or 'r.html'),content_type='text/javascript' if r.request.url.endswith('.js') else 'text/html'))
        g.goto('http://a.test/r.html');g.wait_for_function('window.ok',timeout=60000);return s
    def shot(s,**o):
        k=o.pop('ss',2);w,h=o['w'],o['h'];o.update(w=w*k,h=h*k);im=Image.open(io.BytesIO(base64.b64decode(s.g.evaluate('o=>shot(o)',o).split(',')[1]))).convert('RGBA');return im.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA')
    def __exit__(s,*a):s.b.close();s.p.stop()
