s=open('web.py').read();a=s.index("    for v in views:");b=s.index("    b.close()")
s=s[:a]+'''    sh=lambda:ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    pg.evaluate("__v.view('斜め',1);__v.frame()");sh()
    q0=pg.evaluate("window.__dr().toArray()");pg.click('#drl')
    for i in range(6):pg.wait_for_timeout(60);pg.evaluate("__v.frame()")
    print('ドリル',q0,pg.evaluate("window.__dr().toArray()"));pg.click('[data-part=gun]');pg.evaluate("__v.view('ドリル',1);__v.frame()");sh();pg.evaluate("__v.view('左手',1);__v.frame()");sh();pg.click('#cmp');pg.wait_for_timeout(300);pg.evaluate("__v.frame()");sh()
'''+s[b:]
exec(s)
