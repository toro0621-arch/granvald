s=open('cmph.py').read()
i=s.index("    R_=Image.open");j=s.index('"""\nOX')
s=s[:i]+"""    ims=[]
    for d in ((0,0,1),(-.66,.32,.9),(-1,.12,.2),(-.6,-.45,.9)):
        g.evaluate("([d,x,y,z,w,h])=>__v.ortho(d,x,y,z,w,h,{})",[d,-.95,4.78,0,1.25,['rifle','mg','sword','shield']]);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB').resize((750,750)))
    o=Image.new('RGB',(3000,750));[o.paste(q,(k*750,0)) for k,q in enumerate(ims)];o.save(out);b.close()
"""+s[j:]
exec(s)
