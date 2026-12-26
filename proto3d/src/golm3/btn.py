s=open('web.py').read();a=s.index("    for v in views:");b=s.index("    b.close()")
s=s[:a]+'''    sh=lambda:ims.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB'))
    pg.evaluate("__v.spin(false);__v.view('斜め',1);__v.frame()");sh()
    pg.click('#aim')
    for i in range(60):pg.wait_for_timeout(20);pg.evaluate("__v.frame()")
    sh();pg.click('[data-part=cannon]');pg.click('[data-part=hammer]');pg.evaluate("__v.frame()");sh();pg.click('[data-part=cannon]');pg.click('[data-part=hammer]');pg.click('#eye');pg.click('#cmp');pg.wait_for_timeout(300);pg.evaluate("__v.view('顔',1);__v.frame()");sh()
    print('はみ出し',pg.evaluate("document.documentElement.scrollWidth>innerWidth"),[q for q in pg.evaluate("[...document.querySelectorAll('.row')].map(r=>[r.scrollWidth,r.clientWidth])")])
'''+s[b:]
exec(s)
