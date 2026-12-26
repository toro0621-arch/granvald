"""撮った絵をマップの画像にまとめる：kpack.py 絵のフォルダ e1mapフォルダ srcフォルダ（グラウヴォルフだけ書きかえる）"""
import sys,glob,json,os,math
D,P,S=map(os.path.abspath,sys.argv[1:4]);HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index("M=json")])
S_=640/23;U=json.load(open(P+'/units.json'));C=U['graywolf'];MM=C['mini']
for pat,out,W,key in(('i','graywolf',2400,'at'),('[rw]','graywolf_g',4000,'gt')):
    it=[(os.path.basename(p)[9:-4],*cutp(p)) for p in sorted(glob.glob(f'{D}/graywolf_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/units/{out}.webp',quality=86,alpha_quality=90,method=4);C[key]=at;print(out,sh.size,len(at))
C['org']=[(320-4*S_)/S_,11.5+5.6*math.cos(math.radians(22))];C['s']=S_
gd=lambda k:[round(v/2,4) for v in json.load(open(f'{HERE}/sp/{k}/run.json'))['dist'][:48:4]]
print({k:(len(v),v[-1]) for k,v in C['gd'].items()});C['gd']={'w':gd('w'),'r':gd('r')};print({k:(len(v),v[-1]) for k,v in C['gd'].items()})
print({k:type(v).__name__ for k,v in MM.items()})
MM['at']=sheet(P+'/units/graywolf.webp',C['at'].items(),P+'/units/graywolf_s.webp');MM['gt']=sheet(P+'/units/graywolf_g.webp',C['gt'].items(),P+'/units/graywolf_gs.webp',MW=3000)
json.dump(U,open(P+'/units.json','w'),separators=(',',':'))
