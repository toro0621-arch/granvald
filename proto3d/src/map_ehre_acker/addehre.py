"""マップのページに、ゼクト・エーレ（第4話）とアッカー（第3話、操縦士4人ぶん）を足す：addehre.py e1mapフォルダ"""
import sys,json;P=sys.argv[1]+'/';s=open(P+'index.html').read()
def r(a,b,n=1):
    global s;assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
r('<section id="foes"><h2>盗賊団の動きを見る</h2>','<section id="foes"><h2 id="fh">盗賊団の動きを見る</h2>')
r('data-k="graywolf">グラウヴォルフ</button></div></section>','data-k="graywolf">グラウヴォルフ</button><button data-f="fx" data-k="acker">アッカー</button><button data-f="fx" data-k="ehre">ゼクト・エーレ</button></div></section>')
r("cannon:2400,graywolf:5500},XH","cannon:2400,graywolf:5500,acker:1400,ehre:4500},XH")
r("graywolf:'グラウヴォルフ（ゲルト）'},FC={graywolf:'gert.png'}","graywolf:'グラウヴォルフ（ゲルト）',acker:'アッカー（農民兵）',ehre:'ゼクト・エーレ（ヨハン）'},FC={graywolf:'gert.png',acker:'peasant.png',ehre:'johann.png'}")
r("id:k,foe:k[0]=='f',h:cells.get(key(x,27-y))??0});}","id:k,foe:k[0]=='f',h:cells.get(key(x,27-y))??0});\n // 何機もいるアッカーは、操縦士の服や帽子の色を変える（0＝もとの色、1〜3＝重ねる絵 _p）\n let n=0;for(const u of Object.values(U))if(u.k=='acker')u.w=n++%4;}")
r("'cannon','graywolf'],GP","'cannon','graywolf','ehre','acker'],GP")
r("/cannon|graywolf/.test(k)","/cannon|graywolf|ehre|acker/.test(k)",2)
r("BM[k]=B;delete GP[k];EXL.add(k);}}","BM[k]=B;delete GP[k];EXL.add(k);if(u.who){const p=await pic(k+(dot?'_ps':'_p'));u.who.forEach((w,n)=>{const W=dot?w.mini:w.at,C={};for(const a in W)C[a]=copy(p,W[a]);BM[k+'_'+(n+1)]=C;});}}}")
r("g.drawImage(lit(u.foe&&u.k=='zekt'?'foe':u.k,u.fr),x+r[4]*q-m.org[0]*PX*RS,y+r[5]*q-m.org[1]*PX*RS,r[2]*q,r[3]*q);}","const D=(k,r)=>g.drawImage(lit(k,u.fr),x+r[4]*q-m.org[0]*PX*RS,y+r[5]*q-m.org[1]*PX*RS,r[2]*q,r[3]*q);D(u.foe&&u.k=='zekt'?'foe':u.k,r);const p=u.w&&m.who?.[u.w-1].at[u.fr];if(p)D(u.k+'_'+u.w,p);}")
r("const f=Object.values(U).filter(u=>u.foe);$('foes').hidden=!f.length;","const f=Object.values(U).filter(u=>u.foe);$('foes').hidden=!f.length;$('fh').textContent=cur>2?'敵の動きを見る':'盗賊団の動きを見る';")
r("if(!f){say('戦える敵は全部倒しました。「最初に戻す」で戻せます。');return;}","if(!f){say(Object.values(U).some(o=>o.foe)?'この話の敵の戦闘アニメは、まだありません。':'戦える敵は全部倒しました。「最初に戻す」で戻せます。');return;}")
r("const d=/cannon","const d=/cannon");r(".map(x=>[k+x,d+k+x+'.webp']);})","  .map(x=>[k+x,d+k+x+'.webp']);}),['acker_p','units/acker_p.webp'],['acker_ps','units/acker_ps.webp']")if 0 else 0
i=s.index("return['','_s','_g','_gs'].map(x=>[k+x,d+k+x+'.webp']);}))");s=s[:i]+s[i:].replace("}))}","})),acker_p:'units/acker_p.webp',acker_ps:'units/acker_ps.webp'}",1)
r("u.k=='graywolf'?1.2:1,l=","/graywolf|ehre/.test(u.k)?1.2:1,l=")
open(P+'index.html','w').write(s)
for n,foe in((3,[['acker',8,3],['acker',13,3],['acker',3,6],['acker',20,6]]),(4,[['ehre',7,8]])):
    p=f'{P}maps/{n}/map.json';t=open(p).read();m=json.loads(t);m['ro']['foe']=foe;o=json.dumps(m,separators=(',',':'),ensure_ascii=False);print(n,len(t),len(o));open(p,'w').write(o)
