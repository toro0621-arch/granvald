s=open('cmph.py').read()
i=s.index("    R_=Image.open");j=s.index('"""\nOX')
s=s[:i]+"""    ims=[]
    for md,ph in(('run',.1),('run',.6),('rifle',0),('sword',0)):
        g.evaluate("([m,p])=>{__v.mode(m);__v.set(p,1);for(let i=0;i<20;i++)__v.frame(.05);__v.set(p,1)}",[md,ph])
        for d,x in (((.7,.5,.9),.95),((.6,.5,-.9),.95),((-.7,.5,.9),-.95),((-.6,.5,-.9),-.95)):
            g.evaluate("([d,x,y,z,w,h])=>__v.ortho(d,x,y,z,w,h,{})",[d,x,4.7,0,1.5,['shield']]);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB').resize((600,600)))
    o=Image.new('RGB',(2400,2400));[o.paste(q,(k%4*600,k//4*600)) for k,q in enumerate(ims)];o.save(out);b.close()
"""+s[j:]
exec(s)
