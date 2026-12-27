"""エーレの剣の持ち方と、剣が盾をつらぬいていないかを全コマで調べる（ub.py の中から exec）"""
def chk_kn():
    g=GEO['shield'];g=np.array(g);n=np.array(SN0);c0=np.median(g@n);z=g[:,2];h=np.array([n[1],-n[0],0]);h/=np.linalg.norm(h);u=g@h
    def inside(p):
        zz=p[2];m=abs(z-zz)<.10
        return m.sum()>3 and u[m].min()<p@h<u[m].max()
    for nm,f in FIG.items():
        if f['p'].get('sw')=='plant':continue
        W,pos,X=solve(f['p']);O=world(W,pos)
        ax=(J['hand_R']-J['fore_R']).normalized();fa=W['fore_R']@ax;bl=(W['sword']@SAX).normalized();ang=math.degrees(fa.angle(bl))
        hi=False;S=[]
        # 盾の位置は pos で直しているので、手（取っ手）から出す
        sp=X['pos'].get('shield');fo=O['fore_L'];so=fo[1]+fo[0]@V((sp[0],-sp[2],sp[1])) if sp else O['shield'][1]
        for t in np.linspace(.15,1,40):
            p=O['sword'][1]+O['sword'][0]@(STIP*t);l=np.array(W['shield'].inverted()@(p-so));S.append((l@n-c0,inside(l)))
        for a,b in zip(S,S[1:]):
            if a[0]*b[0]<=0 and (a[1] or b[1]):hi=True
        near=min((abs(s[0]) for s in S if s[1]),default=9)
        print(nm,'手首',X.get('wr'),'ひねり',X.get('tw'),'刃と前腕',round(ang),'盾まで',round(near,2),'★刺さる' if hi else '')

def chk_sh():
    g=GEO['shield'];n=np.array(SN0);dn=g@n;print('盾の厚み',round(dn.min(),2),round(np.median(dn),2),round(dn.max(),2),list(GEO))
    h=np.array([n[1],-n[0],0]);h/=np.linalg.norm(h);u=g@h;Z=np.linspace(g[:,2].min(),g[:,2].max(),25);lo=[];hi=[];mx=[]
    for z in Z:m=abs(g[:,2]-z)<.09;lo.append(u[m].min() if m.any() else 0);hi.append(u[m].max() if m.any() else 0);mx.append(dn[m].max() if m.any() else 0)
    for nm,f in FIG.items():
        W,pos,X=solve(f['p']);O=world(W,pos);sp=X['pos'].get('shield');fo=O['fore_L'];so=fo[1]+fo[0]@V((sp[0],-sp[2],sp[1]));R=np.array(W['shield']);r=[]
        for k in GEO:
            if k in('shield','sword','rifle','hand_L') or k not in O:continue
            p=(GEO[k][::3]@np.array(O[k][0]).T+np.array(O[k][1])-np.array(so))@R;zz=p[:,2];uu=p@h;m=(zz>Z[0])&(zz<Z[-1]);a=np.interp(zz,Z,lo)+.03;b=np.interp(zz,Z,hi)-.03;c=np.interp(zz,Z,mx);q=(m&(uu>a)&(uu<b)&(p@n>c+.005)&(p@n<c+1.2));back=(m&(uu>a)&(uu<b)&(p@n<c)).any()
            if q.sum()>2 and back:r.append((k,int(q.sum()),round(float((p@n-c)[q].max()),2)))
        if r:print('盾',nm,r)
chk_kn()
chk_sh()
