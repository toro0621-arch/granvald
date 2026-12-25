s=open('addw.py').read()
def r(a,b):
    global s; assert s.count(a)>=1,a[:70]; s=s.replace(a,b,1)
# 湖：ゆらめきを大きく・はっきり
r("else{a=texture2D(N,q*.115+vec2(T*.0085,T*.0060));b=texture2D(N,q*.23+vec2(-T*.0105,T*.0085));off=(a.rg+b.rg-1.)*vec2(13.,8.)+vec2(sin(T*.95+p.y*1.3+a.r*5.),cos(T*.75+p.x*1.1+b.r*5.))*1.7;}",
"else{q=p+vec2(sin(T*.8+p.y*.7),cos(T*.65+p.x*.6))*.16;a=texture2D(N,q*.085+vec2(T*.0170,T*.0115));b=texture2D(N,q*.17+vec2(-T*.0200,T*.0165));off=(a.rg+b.rg-1.)*vec2(30.,17.)+vec2(sin(T*1.25+p.y*1.5+a.r*5.),cos(T*1.05+p.x*1.3+b.r*5.))*vec2(4.6,2.8);}")
r("float s1=texture2D(N,cp*.27+d+vec2(T*.010,-T*.008)).b,s2=texture2D(N,cp*.33-d+vec2(-T*.012,T*.011)+.5).b;",
"float lk=river?0.:1.,cz=1.-.42*lk,cv=1.+1.3*lk;d*=1.+.5*lk;d+=lk*vec2(sin(T*1.1+p.y*1.2),cos(T*.9+p.x*1.1))*.012;float s1=texture2D(N,cp*.27*cz+d+vec2(T*.010,-T*.008)*cv).b,s2=texture2D(N,cp*.33*cz-d+vec2(-T*.012,T*.011)*cv+.5).b;")
r("c*=1.+ca*mix(.46,.16,smoothstep(.05,.9,dep));","c*=1.+ca*mix(.46+.22*lk,.16+.38*lk,smoothstep(.05,.9,dep));")
r("sh*(canal?.30:.17)","sh*(canal?.30:river?.17:.30)")
r("(canal?.30:.15)","(canal?.30:river?.15:.26)")
r("lap=.030+.020*sin(T*1.15+p.x*1.1+p.y*.8)","lap=(river?.030:.050)+(river?.020:.034)*sin(T*1.15+p.x*1.1+p.y*.8)")
# 舟：波でゆれる
r("r(\"async function bmap","""r("return g.setTransform" if 0 else " for(let n=0;n<M.occ.length;n++){const o=M.occ[n],r=o.r,x=r[4]",\"\"\" if(BM.bt&&M.bt)for(const b of M.bt){const[sx,sy,sw,sh,X,Y]=b.r,q=M.q,x=X/q+M.img[0],y=Y/q+M.img[1],w=sw/q,h=sh/q;if(x>cam.x+hw||x+w<cam.x-hw||y>cam.y+hh||y+h<cam.y-hh)continue;L.push([b.y,()=>{const t=CALM?0:T,s=b.s,k=M.wt&&M.wt.k==2?1.25:1.8,px=b.c[0]/q+M.img[0],py=b.c[1]/q+M.img[1]+h*.10;g.save();g.translate(px+k*1.6*Math.sin(t*.7+s*2),py+k*(1.5*Math.sin(t*1.7+s)+.6*Math.sin(t*2.9+s*3)));g.rotate(k*(.052*Math.sin(t*1.25+s*1.7)+.020*Math.sin(t*2.3+s)));g.drawImage(BM.bt,sx,sy,sw,sh,x-px,y-py,w,h);g.restore();}]);}
 for(let n=0;n<M.occ.length;n++){const o=M.occ[n],r=o.r,x=r[4]\"\"\")
r("async function bmap""")
s=s.replace("const[a,b,wm]=await","const[a,b,wm,bt]=await").replace("M.wt?pic('wm').catch(()=>null):null])\")","M.wt?pic('wm').catch(()=>null):null,M.bt?pic('bt').catch(()=>null):null])\")").replace("BM.g=t;WA_.set(b,wm);}\")","BM.g=t;BM.bt=bt;WA_.set(b,wm);}\")")
s=s.replace("{wm:d+'water.webp',occ:","{bt:d+'boats.webp',wm:d+'water.webp',occ:").replace("wt:m.wt||null}\")","wt:m.wt||null,bt:m.bt||null}\")").replace("wt:M.wt,oc:\")","wt:M.wt,bt:M.bt,oc:\")")
open('addw2.py','w').write(s)
