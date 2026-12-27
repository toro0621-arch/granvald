s=open('cmph.py').read()
i=s.index("    R_=Image.open");j=s.index('"""\nOX')
s=s[:i]+"""    R_=Image.open('ref/torso.jpg').convert('RGB');S_=.00556;K=1000/440;row=[]
    for d,x,zz,box in(((0,0,1),0,0,(58,190,368,630)),((1,0,0),0,.133,(399,190,659,630)),((0,0,-1),0,0,(675,190,985,630)),((.46,.10,.88),0,.1,(995,190,1305,630))):
        z=4.74-(410-266)*S_
        g.evaluate("([d,x,y,z,w,h])=>__v.ortho(d,x,y,z,w,h,{})",[d,x,z,zz,440*S_,['rifle','mg','sword','shield','arm_L','arm_R','shoulder_L','shoulder_R','thigh_R','thigh_L','head']])
        a=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB');w=int((box[2]-box[0])*K);row.append((R_.crop(box).resize((w,1000),3),a.crop((500-w//2,0,500-w//2+w,1000))))
    o=Image.new('RGB',(sum(p[0].width for p in row),2000));x=0
    for p_ in row:
        for j,q in enumerate(p_):o.paste(q,(x,j*1000))
        x+=p_[0].width
    o.save(out);b.close()
"""+s[j:]
exec(s)
