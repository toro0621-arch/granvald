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
# 歩き：ひじを下げて、ハンマーを体の前で立てて持つ（前は手が肩の後ろへ回っていた）
for n,f in FIG.items():
    if n[0]=='s' and n[1:].isdigit():
        p=f['p'];d=(p['hR'][1]-.35)/.12;p.update(hR=T(2.55,1.75+.08*d,.95-.22*d),eR=T(.7,-.6,-1),wR=T(.22,-.32-.06*d,.92),uR=T(.2,1,.3))
# 振りかぶり（寄り）：振り下ろしの逆回しで持ち上げる（手首が無理に曲がらない）。決めの立ち姿も、歩きと同じ持ち方
_f=[FIG[f'f{i}']['p'] for i in range(7)]
for n,a in zip(('w0','w1','w2','w3'),(mix(_f[4],_f[5],.3),mix(_f[2],_f[3],.7),mix(_f[1],_f[2],.2),mix(_f[0],_f[1],.3))):
    q=FIG[n]['p'];FIG[n]['p']=dict(q,**{k:a[k] for k in('hR','eR','wR','uR','eL','hd')},tr=T(q['tr'][0],0,q['tr'][2]))
FIG['win']['p'].update(hR=T(2.2,1.95,.75),eR=T(.7,-.6,-1),wR=T(.10,-.10,.97),uR=T(.2,1,.3))
