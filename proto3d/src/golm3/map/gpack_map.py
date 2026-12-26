"""撮った絵をマップの画像にまとめる：gpack_map.py 絵のフォルダ e1mapフォルダ srcフォルダ（ゴルム改だけ書きかえる。歩きだけで、走りはない）"""
import sys,glob,json,os,math
D,P,S=map(os.path.abspath,sys.argv[1:4]);HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index("M=json")])
M=json.load(open(P+'/meta.json'));C=M['golm']
for pat,out,W,key in(('i','golm',2400,'at'),('w','golm_g',4000,'gt')):
    it=[(p.split('golm_')[-1][:-4],*cutp(p)) for p in sorted(glob.glob(f'{D}/golm_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/{out}.webp',quality=86,alpha_quality=90,method=4);C[key]=at;print(out,sh.size,len(at))
C['org']=[(320-4.3*32)/32,10+5.6*math.cos(math.radians(22))];C['s']=32.;C['wc']=1200;C['gd']={'w':[round(v/2,4) for v in json.load(open(HERE+'/sp/w/run.json'))['dist'][:48:4]]}
M['mini']['golm']=sheet(P+'/golm.webp',C['at'].items(),P+'/golm_s.webp');M['mini']['gait']['golm']=sheet(P+'/golm_g.webp',C['gt'].items(),P+'/golm_gs.webp',MW=3000)
json.dump(M,open(P+'/meta.json','w'),separators=(',',':'))
