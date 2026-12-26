import re
s=open('web.py').read()
a=s.index("    for v in views:");b=s.index("    b.close()")
s=s[:a]+'''    for q in('#stow','[data-part=rifle]','[data-part=axe]','#stow','[data-part=axe]'):
        pg.click(q);pg.wait_for_timeout(150);pg.evaluate("__v.view('正面',1);__v.frame();__v.frame()");ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
'''+s[b:]
exec(s)
