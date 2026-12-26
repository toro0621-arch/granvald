for n,f in FIG.items():
    p=f['p']
    if n[0]=='y' or n=='ev':
        a=max(0,p['hR'][2]+.5);p['hR']=T(3.05,.25+.1*a,-.45+.28*a);p['eR']=T(1,-.8,.1);p['wR']=T(.45,.35,-1);p['uR']=T(0,1,.4)
for n,f in FIG.items():
    p=f['p']
    if n in('f0','f1','f2','w1','w2','w3'):p['eR']=T(.45,1,-.1);p['eL']=T(.45,1,-.1)
    if n in('f3','f4','f5','f6','w0'):p['eR']=T(.8,-.1,-.8);p['eL']=T(.8,-.1,-.8)
FIG['front']['cam']=dict(muz=(3.0,.10,-.55),lens=19,look=(.16,.42,.02))
for f in FIG.values():
    c=f['cam']
    if c.get('h')==15.5 and c.get('shift'):f['cam']=dict(c,h=17.,shift=4.64)      # 肩の砲が背が高いので、少し引いて上が切れないように
