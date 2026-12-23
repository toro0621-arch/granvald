import anim,anim_old
for n in('cal','zekt'):
    print(n,','.join(f'{a}{i}' for a,f in anim.AN[n].items() if not a.endswith('Mark') for i,p in enumerate(f) if any(k not in anim_old.AN[n][a][i] and (k!='kn' or abs(p[k]-.25)>1e-6) or (k in anim_old.AN[n][a][i] and str(p[k])!=str(anim_old.AN[n][a][i][k])) for k in p)))
