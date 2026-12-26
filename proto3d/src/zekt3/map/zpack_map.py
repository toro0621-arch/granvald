"""撮った絵をマップの画像にまとめる：zpack_map.py 絵のフォルダ e1mapフォルダ srcフォルダ（ゼクトだけ書きかえる）"""
import sys,glob,json,os
D,P,S=map(os.path.abspath,sys.argv[1:4]);HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index("M=json")])
M=json.load(open(P+'/meta.json'));C=M['zekt']
for pat,out,W,key in(('i','zekt',2400,'at'),('[wr]','zekt_g',4000,'gt')):
    it=[(p.split('zekt_')[-1][:-4],*cutp(p)) for p in sorted(glob.glob(f'{D}/zekt_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/{out}.webp',quality=86,alpha_quality=90,method=4);assert set(at)==set(C[key]),set(C[key])^set(at);C[key]=at;print(out,sh.size,len(at))
for k in 'wr':C['gd'][k]=[round(v/2,4) for v in json.load(open(f'{HERE}/sp/{k}/run.json'))['dist'][:48:4]]
M['mini']['zekt']=sheet(P+'/zekt.webp',C['at'].items(),P+'/zekt_s.webp');M['mini']['foe']=sheet(P+'/zekt.webp',C['at'].items(),P+'/foe_s.webp',FOE);M['mini']['gait']['zekt']=sheet(P+'/zekt_g.webp',C['gt'].items(),P+'/zekt_gs.webp',MW=3000)
json.dump(M,open(P+'/meta.json','w'),separators=(',',':'))
